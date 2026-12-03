"""Preflight a Lab typography revision against the frozen brief and the operator's frame manifest."""

import base64
import hashlib
import json
import re
from uuid import UUID, uuid5

from sqlalchemy import text

from app.adapters.motion_html_renderer import RenderAsset, RenderBundle
from app.schemas.motion_production import HTMLMotionComposition
from app.services.auth import AuthError
from app.services.creation_lab_checkpoints import LabMotionCheckpoints
from app.services.motion_context import digest
from app.services.motion_plan import validate_motion_plan
from app.services.motion_render_profile import render_profile
from app.services.motion_storyboard_frames import storyboard_moments
from app.services.motion_storyboards import MotionStoryboards
from app.services.motion_video_continuity import maybe_normalize_video_html
from app.services.motion_video_reel import render_scene_init


def revise_titles(packet, spec):
    from app.services.creation_lab_motion_resume import adjust_overlay_text

    ctx = packet["recovery_context"]
    original = HTMLMotionComposition.model_validate(packet["composition"])
    doc = original.model_dump(mode="json")
    html = maybe_normalize_video_html(original.html, doc["motion_plan"], ctx)
    if spec.get("reflow_text"):
        return reflow_reviewed_text(original, ctx, spec["reflow_text"])
    titles = spec["titles"]
    declared = {e.id for s in original.motion_plan.scenes for e in s.elements if e.role == "text"}
    if not titles or any(t not in declared or not re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]*", t) for t in titles):
        raise AuthError("MOTION_OVERLAY_ADJUSTMENT_INVALID", 409)
    size, height = spec["font_size"], spec["height"]
    ink = ctx["creative_brief"]["palette"]["roles"]["ink"]
    if not (
        type(size) is int
        and 28 <= size <= 130
        and type(height) is int
        and size <= height <= 300
        and re.fullmatch(r"#[a-fA-F0-9]{6}", ink)
    ):
        raise AuthError("MOTION_OVERLAY_ADJUSTMENT_INVALID", 409)
    html = adjust_overlay_text(original.model_copy(update={"html": html}), ctx, spec["edges"]).html
    labels = [f'[id="{t}"]' for t in titles]
    parents = ",".join(f"div:has(>{label})" for label in labels)
    css = (
        f"{parents}{{height:{height}px!important}} "
        + ",".join(labels)
        + f"{{font-size:{size}px!important;text-shadow:0 2px 6px {ink},0 1px 16px {ink}!important}}"
    )
    doc["html"] = html.replace("</head>", "<style>" + css + "</style></head>", 1)
    if spec["finish_on_source"]:
        edit = doc["motion_plan"]["scenes"][-1]["video_layout"]["edit"]
        if edit["transition"] not in {"fade", "dissolve"}:
            raise AuthError("MOTION_RECAPTURE_INPUT_CHANGED", 409)
        edit["transition"] = "cut"
    return HTMLMotionComposition.model_validate(doc)


def reflow_reviewed_text(original, context, identifier):
    """Keep the planned logo/rule/text hierarchy when a two-line block exceeds the video safe area."""
    from app.services.creation_lab_motion_resume import adjust_overlay_text
    from app.services.motion_planned_type import text_width

    doc = original.model_dump(mode="json")
    for scene in doc["motion_plan"]["scenes"]:
        element = next((e for e in scene["elements"] if e["id"] == identifier and e["role"] == "text"), None)
        if element:
            break
    else:
        raise AuthError("MOTION_OVERLAY_ADJUSTMENT_INVALID", 409)
    direction = next(d for d in doc["scene_direction"]["scenes"] if d["scene_id"] == scene["id"])
    treatment = next(e for e in direction["elements"] if e["element_id"] == identifier)
    copy = next(t["string"] for t in scene["scene_record"]["concept"]["text"] if t["element_id"] == identifier)
    coords = re.search(r"x=(\d+) px, y=(\d+) px, largura máxima (\d+) px", element["coordination"], re.I)
    font = re.search(r"(\d+) px", treatment["appearance"])
    width = text_width(treatment["appearance"], " ".join(copy.split()))
    if not coords or not font or width is None or "duas linhas" not in treatment["appearance"].lower():
        raise AuthError("MOTION_OVERLAY_ADJUSTMENT_INVALID", 409)
    x, y, available = map(int, coords.groups())
    size = int(font[1])
    canvas = context["output"]
    # Include every authored vertical offset, even during the entrance.
    shift = max(json.loads(b[k]).get("y", 0) for b in element["beats"] for k in ("start_state", "end_state"))
    bottom = canvas["height"] * 0.78
    if not (
        y + 2 * size > bottom >= y + size + shift
        and width <= available
        and x >= canvas["width"] * 0.04
        and x + available <= canvas["width"] * 0.96
    ):
        raise AuthError("MOTION_OVERLAY_ADJUSTMENT_INVALID", 409)
    html = adjust_overlay_text(original, context, {identifier: {"top": y, "edge": "ink"}}).html
    selector = f'[id="{identifier}"]'
    css = (
        f"div:has(>{selector}){{height:{size}px!important}}"
        f"{selector}{{white-space:nowrap!important;font-size:{size}px!important;line-height:1!important}}"
    )
    doc["html"] = html.replace("</head>", "<style>" + css + "</style></head>", 1)
    for obj, field in ((element, "coordination"), (treatment, "appearance")):
        obj[field] = re.sub("duas linhas", "uma linha", obj[field], flags=re.I)
    return HTMLMotionComposition.model_validate(doc)


async def qualify(runner, actor, source, spec, expected_frames):
    requests = runner.requests
    run = requests.run_id
    async with requests.database.transaction(UUID(int=0), actor) as db:
        row = await requests.execution.guard(db, actor, run, "admin.creation_lab.storyboard.resume", read_only=True)
        reflow = bool(spec.get("reflow_text"))
        status = (row["state"], row["failure_code"])
        required = (
            ("uncertain", "MOTION_STORYBOARD_VISUAL_REVISION_LIMIT")
            if reflow
            else ("failed", "MOTION_CREATIVE_BRIEF_DRIFT")
        )
        if row["origin"] != "lab" or status != required or row["execution_event_id"] != source:
            raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
        await requests.scope(db, row)
        row = await requests.normalized(db, row)
        effect = await LabMotionCheckpoints(requests, runner.store).effect(db, row, source)
        if not effect or (effect["kind"], effect["state"], effect["provider"], effect["reserved_usd_micros"]) != (
            "render",
            "received" if reflow else "claimed",
            None,
            0,
        ):
            raise AuthError("CREATION_LAB_RECOVERY_SOURCE_MISSING", 409)
        packet = requests.context.open(effect["request_ciphertext"])
        if digest(packet) != effect["request_hash"] or packet.get("purpose") != "storyboard":
            raise AuthError("MOTION_RECAPTURE_EVIDENCE_CHANGED", 409)
        if reflow:
            checkpoints = LabMotionCheckpoints(requests, runner.store)
            critique = await checkpoints.effect(db, row, uuid5(source, "visual-review"))
            if not critique or critique["state"] != "received" or not critique["response_ciphertext"]:
                raise AuthError("CREATION_LAB_RECOVERY_SOURCE_MISSING", 409)
            review = requests.context.open(critique["response_ciphertext"]).get("review") or {}
            if review.get("verdict") != "needs_revision" or not any(
                issue["actionable"]
                and issue.get("repair_kind") == "implementation"
                and spec["reflow_text"] in (issue.get("localization") or {}).get("element_ids", [])
                for issue in review.get("issues", [])
            ):
                raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
            baseline = requests.context.open(effect["response_ciphertext"])["frames"]
        snapshot = requests.context.open(row["snapshot_ciphertext"])
        music = await db.scalar(
            text(
                "SELECT result_ciphertext FROM motion_music WHERE tenant_id=:t AND business_id=:b AND operation_id=:op"
            ),
            {"t": row["tenant_id"], "b": row["business_id"], "op": uuid5(run, "video-music-library:0")},
        )
    assets = list((await runner.inputs.prepare(snapshot)).assets)
    if music:
        data = base64.b64decode(requests.context.open(music)["data"], validate=True)
        assets.append(RenderAsset("assets/video-music.mp3", "audio/mpeg", data, hashlib.sha256(data).hexdigest()))
    if packet["assets"] != [{"id": a.id, "sha256": hashlib.sha256(a.data).hexdigest()} for a in assets]:
        raise AuthError("MOTION_RECAPTURE_INPUT_CHANGED", 409)
    ctx = packet["recovery_context"]
    original = HTMLMotionComposition.model_validate(packet["composition"])
    if digest(render_scene_init(original, ctx)) != packet["executed_scene_init_sha256"]:
        raise AuthError("MOTION_RECAPTURE_INPUT_CHANGED", 409)
    composition = revise_titles(packet, spec)
    duration = composition.motion_plan.duration_ms
    validate_motion_plan(composition, ctx, duration_ms=duration, asset_ids={a.id for a in assets})
    moments = storyboard_moments(composition, ctx)
    if list(moments) != packet["moments"]:
        raise AuthError("MOTION_RECAPTURE_EVIDENCE_CHANGED", 409)
    bundle = RenderBundle(
        composition.html,
        render_scene_init(composition, ctx),
        tuple(assets),
        composition.audio.model_dump(mode="json"),
        **render_profile(ctx, duration),
        sample_times_ms=tuple(m["requested_ms"] for m in moments),
        movement_runtime_sha256=packet["movement_runtime_sha256"],
        element_runtime_sha256=packet["element_runtime_sha256"],
        frames_only=True,
    )
    rendered = await runner.renderer.render(bundle, operation_id=uuid5(source, "qualify:" + digest(spec)))
    MotionStoryboards.validate_frames(rendered, moments)
    frames = [{"ms": f.ms, "sha256": f.sha256} for f in rendered.evidence]
    if reflow:
        scene = next(s for s in composition.motion_plan.scenes if any(e.id == spec["reflow_text"] for e in s.elements))

        def protected(frame):
            return not scene.start_ms <= frame["ms"] < scene.end_ms

        if list(filter(protected, frames)) != list(filter(protected, baseline)) or frames == baseline:
            raise AuthError("MOTION_RECAPTURE_EVIDENCE_CHANGED", 409)
    if (expected_frames is not None or not reflow) and frames != expected_frames:
        raise AuthError("MOTION_RECAPTURE_EVIDENCE_CHANGED", 409)
    return requests.context.seal(
        {
            "qualified_revision": {
                "run": str(run),
                "source": str(source),
                "spec": spec,
                "request_hash": digest(packet),
                "composition_hash": digest(composition.model_dump(mode="json")),
                "frames": frames,
            }
        }
    )
