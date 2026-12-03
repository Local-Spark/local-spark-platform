"""Supplement a visual critique when its storyboard lacks one side of a scene cut."""

from dataclasses import replace
from uuid import uuid5

from app.adapters.motion_html_renderer import RenderBundle
from app.services.auth import AuthError
from app.services.motion_context import digest
from app.services.motion_elements import elements_hash
from app.services.motion_movement import movement_hash
from app.services.motion_render_profile import render_profile
from app.services.motion_video_reel import render_scene_init


def missing_cut_frames(cuts, frames):
    times = [frame.ms for frame in frames]
    missing = set()
    for cut in cuts:
        first = (cut * 30 + 999) // 1000
        if not any(0 < cut - t <= 200 for t in times):
            missing.add(first - 1)
        if not any(0 <= t - cut <= 200 for t in times):
            missing.add(first)
    return sorted(missing)


async def supplement_cut_frames(row, token, prepared, composition, rendered, effects, renderer, operation):
    if not prepared.context.get("design_system_contract", {}).get("storyboard_visual_gate"):
        return rendered
    plan = composition.motion_plan
    indices = missing_cut_frames([s.start_ms for s in plan.scenes[1:]], rendered.evidence)
    if not indices:
        return rendered
    ctx = prepared.context
    policy = (ctx.get("creative_contract") or {}).get("temporal_review") or {}
    excess = len(rendered.evidence) + len(indices) - min(64, policy.get("max_frames", 64))
    retained = rendered.evidence
    if excess > 0:
        from app.services.motion_storyboard_frames import storyboard_moments

        optional = {
            moment["frame_index"]
            for moment in storyboard_moments(composition, ctx)
            if moment.get("kind") == "global" and not moment.get("composition_card")
        }
        cuts = [scene.start_ms for scene in plan.scenes[1:]]
        removable = [
            f for f in rendered.evidence if f.frame_index in optional and all(abs(f.ms - cut) > 200 for cut in cuts)
        ]
        if len(removable) < excess:
            # Preserve complete motion-event sequences and the captured evidence budget.
            return rendered
        omitted = {f.frame_index for f in removable[-excess:]}
        retained = tuple(f for f in rendered.evidence if f.frame_index not in omitted)
    key = uuid5(operation, "review-cut-neighbors")
    script = render_scene_init(composition, ctx)
    bundle = RenderBundle(
        composition.html,
        script,
        prepared.assets,
        prepared.audio,
        **render_profile(ctx, plan.duration_ms),
        sample_times_ms=tuple((i * 1000 + 29) // 30 for i in indices),
        movement_runtime_sha256=movement_hash(ctx),
        element_runtime_sha256=elements_hash(ctx),
        frames_only=True,
    )
    await effects.claim(
        row,
        token,
        key,
        "render",
        {
            "purpose": "review_cut_neighbors",
            "frame_indices": indices,
            "scene_hash": digest(script),
            "composition_hash": digest(composition.model_dump(mode="json")),
            "assets": [{"id": a.id, "sha256": a.sha256} for a in prepared.assets],
        },
    )
    extra = await renderer.render(bundle, operation_id=key)
    if (
        extra.mp4
        or extra.diagnostics.get("evidence_source") != "browser_keyframes"
        or [f.frame_index for f in extra.evidence] != indices
    ):
        raise AuthError("MOTION_STORYBOARD_FRAMES_INVALID", 409)
    await effects.received(row, token, key, {"frames": [{"ms": f.ms, "sha256": f.sha256} for f in extra.evidence]})
    return replace(rendered, evidence=tuple(sorted((*retained, *extra.evidence), key=lambda f: f.ms)))
