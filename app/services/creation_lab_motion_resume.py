"""Resume a failed private Reel from a completed storyboard render receipt."""

import base64
import hashlib
import json
import re
from dataclasses import replace
from datetime import UTC, datetime
from uuid import UUID, uuid4, uuid5

from sqlalchemy import text

from app.adapters.motion_html_renderer import RenderedFrame, RenderedMotion
from app.schemas.motion_production import HTMLMotionComposition, MotionConstructionPlan, MotionReview
from app.services.auth import AuthError
from app.services.content_pieces import _event
from app.services.creation_lab_drafts import ZERO
from app.services.motion_context import digest
from app.services.motion_elements import elements_hash
from app.services.motion_movement import movement_hash
from app.services.motion_music import MotionMusic
from app.services.motion_person_mask_execution import MotionPersonMask
from app.services.motion_stock_execution import MotionStock


def resume_id(run: UUID, operation: UUID | None = None) -> UUID:
    return uuid5(run, f"lab:recover-storyboard:{operation or '1'}")


FINAL_RENDER_RETRIES = {
    "MOTION_VIDEO_READABLE_ACTION_OVERLAY_REQUIRED": "approved-final-render-retry",
    "MOTION_VIDEO_GUARD_CHANGED": "approved-render-guard-patch",
    "MOTION_RENDER_DEADLINE": "approved-render-duration-retry",
}


def is_final_render_retry(run, event):
    return any(event == uuid5(run, label) for label in FINAL_RENDER_RETRIES.values())


async def retry_approved_render(requests, actor, *, executor_image=None):
    """Resume only an approved, unmodified board after an unpaid local render failure."""
    run = requests.run_id
    async with requests.database.transaction(ZERO, actor) as db:
        row = await requests.execution.guard(db, actor, run, "admin.creation_lab.storyboard.resume")
        previous = row["execution_event_id"]
        retry = is_final_render_retry(run, previous)
        label = FINAL_RENDER_RETRIES.get(row["failure_code"])
        if retry and row["state"] in {"queued", "running", "completed"}:
            return previous
        if (
            not label
            or (row["origin"], row["state"]) != ("lab", "failed")
            or row["format"] not in {"reel", "story_video", "carousel_motion"}
        ):
            raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
        if not retry and previous != uuid5(run, "motion.storyboard_approved"):
            raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
        event = uuid5(run, label)
        if event == previous:
            return event
        # A guard hash mismatch happens before the replacement render claims an effect.
        source = uuid5(previous if retry and row["failure_code"] != "MOTION_VIDEO_GUARD_CHANGED" else run, "render:0")
        board = await db.scalar(
            text("""SELECT c.content_sha256 FROM creation_lab_checkpoints c
            JOIN creation_lab_effects e ON e.run_id=c.run_id AND e.id=:source
            WHERE c.run_id=:run AND c.stage='storyboard' AND c.decision='approve' AND c.consumed
            AND e.kind='render' AND e.state='claimed' AND e.provider IS NULL AND e.reserved_usd_micros=0
            AND NOT EXISTS(SELECT 1 FROM creation_lab_versions WHERE run_id=:run)"""),
            {"run": run, "source": source},
        )
        if not board or not row["trace_expires_at"] or row["trace_expires_at"] <= datetime.now(UTC):
            raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
        normalized = await requests.normalized(db, row)
        if executor_image is not None:
            if (
                row["failure_code"] != "MOTION_RENDER_DEADLINE"
                or executor_image != requests.settings.motion_renderer_image
            ):
                raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
            await requests.current(db, normalized, executor_image=executor_image)
        else:
            await requests.current(db, normalized)
        await db.execute(
            text("""INSERT INTO creation_lab_trace(id,run_id,effect_id,stage,slot,payload_ciphertext)
            VALUES(:event,:run,:source,'storyboard_recovery','evidence',:cipher)"""),
            {
                "event": event,
                "run": run,
                "source": source,
                "cipher": requests.context.seal({"value": {"approved_board": board, "executor_image": executor_image}}),
            },
        )
        await requests.execution.event(db, run, uuid5(event, "queued"), "run.recovery_requested", event)
        await db.execute(
            text("""UPDATE creation_lab_runs SET state='queued',execution_token=NULL,
            execution_event_id=:event,finished_at=NULL,failure_code=NULL WHERE id=:run"""),
            {"run": run, "event": event},
        )
        await _event(db, row["tenant_id"], row["business_id"], actor, run, "creation_lab.requested", event_id=event)
        return event


async def recovery_event(db, run, event_id, kind):
    if kind != "creation_lab.requested" or event_id == uuid5(run, kind):
        return False
    return bool(
        await db.scalar(
            text("""SELECT 1 FROM creation_lab_trace
        WHERE id=:id AND run_id=:run AND stage='storyboard_recovery' AND slot='evidence'"""),
            {"id": event_id, "run": run},
        )
    )


def needs_repeatability_evidence(receipt):
    review = receipt.get("review") or {}
    return (
        review.get("verdict") == "insufficient_evidence" and not review.get("issues")
        and {check["name"] for check in review.get("design_checks", []) if check["status"] == "uncertain"}
        == {"seek_determinism"}
        and all(check["status"] != "fail" for check in review["design_checks"])
    )


def credit_rejection(receipt: dict[str, object]) -> bool:
    if receipt.get("error_code") not in {"MOTION_AI_HTTP_FAILED", "MOTION_AI_CREDITS_EXHAUSTED"}:
        return False
    encoded = receipt.get("raw_response_base64")
    if not isinstance(encoded, str):
        return False
    try:
        raw = json.loads(base64.b64decode(encoded, validate=True))
        return (
            isinstance(raw, dict)
            and isinstance(raw.get("error"), dict)
            and raw["error"].get("code") == "credit_balance_exhausted"
        )
    except (KeyError, TypeError, ValueError):
        return False


def adjust_overlay_text(composition, context, adjustments):
    """Apply operator typography to declared text and its dedicated backing only."""
    colors = (context.get("creative_brief") or {}).get("palette", {}).get("roles", {})
    ids = {e.id for scene in composition.motion_plan.scenes for e in scene.elements if e.role == "text"}
    rules = []
    for identifier, style in adjustments.items():
        if (
            identifier not in ids
            or not re.fullmatch(r"[a-zA-Z][a-zA-Z0-9_-]*", identifier)
            or not isinstance(style, dict)
            or not style
            or style.keys() - {"weight", "top", "surface", "edge"}
        ):
            raise AuthError("MOTION_OVERLAY_ADJUSTMENT_INVALID", 409)
        selector = f'[id="{identifier}"]'
        parent = f"div:has(>{selector})"
        if "weight" in style:
            weight = style["weight"]
            if type(weight) is not int or weight not in (400, 500, 600, 700):
                raise AuthError("MOTION_OVERLAY_ADJUSTMENT_INVALID", 409)
            rules.append(f"{selector}{{font-weight:{weight}!important}}")
        if "top" in style:
            top = style["top"]
            if type(top) is not int or not 0 <= top < 1280:
                raise AuthError("MOTION_OVERLAY_ADJUSTMENT_INVALID", 409)
            rules.append(f"{parent}{{top:{top}px!important}}")
        if "edge" in style:
            role = style["edge"]
            color = colors.get(role) if isinstance(role, str) else None
            if not color or not re.fullmatch(r"#[a-fA-F0-9]{6}", color):
                raise AuthError("MOTION_OVERLAY_ADJUSTMENT_INVALID", 409)
            rules.append(f"{selector}{{-webkit-text-stroke:1.5px {color}!important;paint-order:stroke fill}}")
        if "surface" in style:
            role = style["surface"]
            color = colors.get(role) if isinstance(role, str) else None
            if not color or not re.fullmatch(r"#[a-fA-F0-9]{6}", color):
                raise AuthError("MOTION_OVERLAY_ADJUSTMENT_INVALID", 409)
            rules.append(f"{parent}{{background-color:{color}!important}}")
    html, matches = re.subn(
        r"</head\s*>", "<style>" + "".join(rules) + "</style></head>", composition.html, count=1, flags=re.I
    )
    if not matches:
        raise AuthError("MOTION_OVERLAY_ADJUSTMENT_INVALID", 409)
    return composition.model_copy(update={"html": html})


async def request_resume(
    requests,
    actor,
    source=None,
    operation=None,
    revised_plan: MotionConstructionPlan | None = None,
    *,
    additional_visual_direction: str | None = None,
    direction_reference_jpeg: bytes | None = None,
    retry_interrupted_plan: bool = False,
    approved_insert: tuple[bytes, int, int, int, str] | None = None,
    reading_evidence: dict | None = None,
    text_adjustments: dict | None = None,
    qualified_receipt=None,
    authorize_second_visual_round: bool = False,
):
    run = requests.run_id
    retry_materials = bool(source and operation == uuid5(source, "apply-saved-review:restore-materials"))
    bounded_repair = bool(source and operation == uuid5(source, "apply-saved-review:bounded-repair"))
    restore_base = bool(source and operation == uuid5(source, "apply-saved-review:restore-base"))
    if authorize_second_visual_round and (not source or (
        operation != uuid5(source, "apply-saved-review:round-2") and not retry_materials and not restore_base and not bounded_repair
    )):
        raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
    qualified = requests.context.open(qualified_receipt)["qualified_revision"] if qualified_receipt else None
    if qualified and (
        qualified["run"] != str(run) or qualified["source"] != str(source)
        or operation != uuid5(source, "qualified-revision:" + digest(qualified))
        or any((revised_plan, additional_visual_direction, direction_reference_jpeg, retry_interrupted_plan,
                approved_insert, reading_evidence, text_adjustments))
    ):
        raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
    reference = None
    if direction_reference_jpeg is not None:
        from io import BytesIO
        from PIL import Image

        if not additional_visual_direction or not 0 < len(direction_reference_jpeg) <= 262144:
            raise AuthError("MOTION_DIRECTION_REFERENCE_INVALID", 422)
        try:
            with Image.open(BytesIO(direction_reference_jpeg)) as image:
                if image.format != "JPEG" or max(image.size) > 2048:
                    raise ValueError
                image.verify()
        except (OSError, ValueError) as exc:
            raise AuthError("MOTION_DIRECTION_REFERENCE_INVALID", 422) from exc
        reference = base64.b64encode(direction_reference_jpeg).decode("ascii")
    event = resume_id(run, operation)
    from app.services.motion_approved_insert import insert_descriptor

    insert = {**insert_descriptor(*approved_insert), "receipt_id": str(event)} if approved_insert else None
    async with requests.database.transaction(ZERO, actor) as db:
        row = await requests.execution.guard(db, actor, run, "admin.creation_lab.storyboard.resume")
        if row["origin"] != "lab" or row["format"] not in {"reel", "story_video", "carousel_motion"}:
            raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
        existing = await db.scalar(
            text(
                "SELECT effect_id FROM creation_lab_trace WHERE id=:id AND run_id=:run AND stage='storyboard_recovery'"
            ),
            {"id": event, "run": run},
        )
        revision = revised_plan.model_dump(mode="json") if revised_plan else None
        if existing:
            saved = await db.scalar(
                text("SELECT payload_ciphertext FROM creation_lab_trace WHERE id=:id AND run_id=:run"),
                {"id": event, "run": run},
            )
            saved_decision = requests.context.open(saved)["value"]
            if bool(saved_decision.get("authorize_second_visual_round")) != authorize_second_visual_round:
                raise AuthError("CREATION_LAB_RECOVERY_CONFLICT", 409)
            if (saved_decision.get("revised_plan"), saved_decision.get("additional_visual_direction")) != (
                revision,
                additional_visual_direction,
            ):
                raise AuthError("CREATION_LAB_RECOVERY_CONFLICT", 409)
            if additional_visual_direction and saved_decision.get("direction_reference_jpeg") != reference:
                raise AuthError("CREATION_LAB_RECOVERY_CONFLICT", 409)
            if saved_decision.get("text_adjustments") != text_adjustments:
                raise AuthError("CREATION_LAB_RECOVERY_CONFLICT", 409)
            if saved_decision.get("reading_evidence") != reading_evidence:
                raise AuthError("CREATION_LAB_RECOVERY_CONFLICT", 409)
            if saved_decision.get("approved_insert") != insert:
                raise AuthError("CREATION_LAB_RECOVERY_CONFLICT", 409)
            if bool(saved_decision.get("retry_interrupted_plan")) != retry_interrupted_plan:
                raise AuthError("CREATION_LAB_RECOVERY_CONFLICT", 409)
            if source and source != existing:
                raise AuthError("CREATION_LAB_RECOVERY_CONFLICT", 409)
            return {"event_id": event, "source_effect_id": existing, "state": row["state"]}
        if text_adjustments is not None and not (
            text_adjustments
            and source
            and operation
            and (
                row["failure_code"] in {
                    "MOTION_VIDEO_READABLE_ACTION_OVERLAY_REQUIRED", "MOTION_VIDEO_UNPLANNED_OVERLAY",
                    "MOTION_VIDEO_KIT_OVERLAY_REQUIRED"
                }
                and (row["failure_code"] != "MOTION_VIDEO_UNPLANNED_OVERLAY" or source == row["execution_event_id"])
                or (row["failure_code"] == "MOTION_RENDER_EXECUTION_FAILED" and source == row["execution_event_id"])
            )
        ):
            raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
        if (
            source
            and operation == uuid5(source, "revalidate-visual-review")
            and (row["failure_code"] != "MOTION_AI_RESPONSE_INVALID" or source != row["execution_event_id"])
        ):
            raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
        if reading_evidence is not None and (not source or operation != uuid5(source, "resample-approved-insert")):
            raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
        if retry_interrupted_plan and not (
            row["state"] in {"failed", "uncertain"}
            and row["failure_code"]
            in {"MOTION_AI_STREAM_INCOMPLETE", "MOTION_AI_HTTP_FAILED", "MOTION_AI_CREDITS_EXHAUSTED"}
            and source
            and operation == uuid5(source, "authorized-plan-retry")
            and not revised_plan
            and additional_visual_direction is None
        ):
            raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
        operator_revision = bool(source and additional_visual_direction and operation == uuid5(
            source, "operator-storyboard-revision:" + digest(additional_visual_direction)
        ))
        if additional_visual_direction is not None and not (
            (operator_revision or row["failure_code"] == "MOTION_STORYBOARD_VISUAL_REVISION_LIMIT"
             and source == row["execution_event_id"])
            and source is not None
            and operation
            and not revised_plan
            and additional_visual_direction.strip()
            and len(additional_visual_direction) <= 2000
        ):
            raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
        pending_board = None
        if qualified:
            required = ("uncertain", "MOTION_STORYBOARD_VISUAL_REVISION_LIMIT") if qualified["spec"].get("reflow_text") else (
                "failed", "MOTION_CREATIVE_BRIEF_DRIFT"
            )
            if (row["state"], row["failure_code"]) != required or source != row["execution_event_id"]:
                raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
            prior = await db.scalar(text("SELECT payload_ciphertext FROM creation_lab_trace WHERE run_id=:run "
                "AND id=:source AND stage='storyboard_recovery' AND slot='evidence'"), {"run": run, "source": source})
            previous = requests.context.open(prior)["value"].get("supersedes_board") if prior else None
            if previous:
                pending_board = await db.scalar(text("SELECT trace_id FROM creation_lab_checkpoints WHERE run_id=:run "
                    "AND stage='storyboard' AND decision IS NULL AND NOT consumed AND trace_id=:id"),
                    {"run": run, "id": UUID(previous)})
            if not pending_board:
                raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
        initial_review_retry = source and operation == uuid5(source, "authorized-review-retry")
        funded_review_retry = source and operation == uuid5(source, "funded-review-retry")
        repeatability_review = source and operation == uuid5(source, "review-recapture-evidence")
        cut_review = source and operation == uuid5(source, "review-cut-neighbors")
        retry_review = initial_review_retry or funded_review_retry or repeatability_review or cut_review
        if retry_review:
            first_retry = resume_id(run, uuid5(source, "authorized-review-retry"))
            prior_operation = first_retry if funded_review_retry else source
            expected_failure = "MOTION_AI_CREDITS_EXHAUSTED" if funded_review_retry else "MOTION_AI_STREAM_INCOMPLETE"
            if repeatability_review:
                prior_operation = resume_id(run, uuid5(source, "funded-review-retry"))
                expected_failure = "MOTION_STORYBOARD_REVIEW_INSUFFICIENT"
            if cut_review:
                prior_operation = resume_id(run, uuid5(source, "review-recapture-evidence"))
                expected_failure = "MOTION_AI_RESPONSE_INVALID"
            if (
                row["state"] not in {"failed", "uncertain"}
                or row["failure_code"] != expected_failure
                or row["execution_event_id"] != prior_operation
                or any((qualified, insert, additional_visual_direction, text_adjustments, reading_evidence,
                        revised_plan, retry_interrupted_plan))
            ):
                raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
            review_id = uuid5(prior_operation, "visual-review")
            previous_review = (await db.execute(text("""
                SELECT e.state,t.payload_ciphertext FROM creation_lab_effects e
                LEFT JOIN creation_lab_trace t ON t.run_id=e.run_id AND t.effect_id=e.id AND t.slot='response'
                WHERE e.run_id=:run AND e.id=:review AND e.kind='review' AND e.provider='openai'
            """), {"run": run, "review": review_id})).mappings().one_or_none()
            if not previous_review or (
                funded_review_retry and (
                    previous_review["state"] != "received" or not previous_review["payload_ciphertext"]
                    or not credit_rejection(requests.context.open(previous_review["payload_ciphertext"])["value"])
                )
                or cut_review and (previous_review["state"] != "received" or not previous_review["payload_ciphertext"])
                or repeatability_review and (
                    previous_review["state"] != "received" or not previous_review["payload_ciphertext"]
                    or not needs_repeatability_evidence(requests.context.open(previous_review["payload_ciphertext"])["value"])
                )
                or initial_review_retry and previous_review["state"] != "uncertain"
            ):
                raise AuthError("CREATION_LAB_RECOVERY_SOURCE_MISSING", 409)
        saved_feedback = None
        apply_saved = authorize_second_visual_round or source and operation == uuid5(source, "apply-saved-review")
        if apply_saved:
            prior = row["execution_event_id"]
            failure = "MOTION_STORYBOARD_VISUAL_REVISION_REQUIRED"
            if retry_materials or restore_base or bounded_repair:
                failure = "MOTION_PLAN_REVISION_REQUIRED" if restore_base else "MOTION_IMPLEMENTATION_MATERIAL_CHANGED"
                parent_action = "apply-saved-review:restore-materials" if restore_base else "apply-saved-review:round-2"
                if bounded_repair:
                    failure = "MOTION_QUALITY_HISTORICAL_CONTEXT_FORBIDDEN"
                    parent_action = "apply-saved-review:restore-base"
                if prior != resume_id(run, uuid5(source, parent_action)):
                    raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
                original = await db.scalar(text("SELECT payload_ciphertext FROM creation_lab_trace WHERE run_id=:run "
                    "AND id=:prior AND effect_id=:source AND stage='storyboard_recovery' AND slot='evidence'"),
                    {"run": run, "prior": prior, "source": source})
                saved_action = requests.context.open(original)["value"] if original else {}
                submitted = await db.scalar(text("SELECT EXISTS(SELECT 1 FROM creation_lab_effects "
                    "WHERE run_id=:run AND id=:op)"), {"run": run, "op": uuid5(uuid5(prior, "visual-revision"), "generate:0")})
                if restore_base:
                    model_op = uuid5(uuid5(prior, "visual-revision"), "generate:0")
                    result = (await db.execute(text("""SELECT req.payload_ciphertext AS req,res.payload_ciphertext AS res
                        FROM creation_lab_effects e JOIN creation_lab_trace req ON req.run_id=e.run_id AND req.effect_id=e.id
                        AND req.slot='request' JOIN creation_lab_trace res ON res.run_id=e.run_id AND res.effect_id=e.id
                        AND res.slot='response' WHERE e.run_id=:run AND e.id=:id AND e.kind='generate' AND e.state='received'
                    """), {"run": run, "id": model_op})).mappings().one_or_none()
                    if not result or requests.context.open(result["res"])["value"].get("error_code") != failure:
                        raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
                    wire = requests.context.open(result["req"])["value"]["payload"]
                    implementation = json.loads(wire["input"][0]["content"][0]["text"])
                    if implementation.get("construction_stage") != "implementation" or implementation["current_composition"] is not None:
                        raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
                if not saved_action.get("authorize_second_visual_round") or (submitted and not restore_base):
                    raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
                if saved_action.get("review_event"):
                    prior = UUID(saved_action["review_event"])
                else:
                    prior = resume_id(run, uuid5(source, "review-cut-neighbors"))
            if row["failure_code"] != failure or any((
                qualified, insert, additional_visual_direction, text_adjustments, reading_evidence,
                revised_plan, retry_interrupted_plan,
            )):
                raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
            history = (await db.execute(text("""
                SELECT g.payload_ciphertext AS gap, t.payload_ciphertext AS response
                FROM creation_lab_trace r JOIN creation_lab_trace g ON g.run_id=r.run_id AND g.id=:gap
                JOIN creation_lab_effects e ON e.run_id=r.run_id AND e.id=:review
                JOIN creation_lab_trace t ON t.run_id=e.run_id AND t.effect_id=e.id AND t.slot='response'
                WHERE r.run_id=:run AND r.id=:prior AND r.effect_id=:source AND r.stage='storyboard_recovery'
                AND r.slot='evidence' AND g.stage='storyboard_recovery' AND g.slot='evidence'
                AND e.kind='review' AND e.state='received'
            """), {"run": run, "prior": prior, "source": source, "gap": uuid5(prior, "review-feedback"),
                   "review": uuid5(prior, "visual-review")})).mappings().one_or_none()
            if not history:
                raise AuthError("CREATION_LAB_RECOVERY_SOURCE_MISSING", 409)
            saved = requests.context.open(history["gap"])["value"]
            review = MotionReview.model_validate(requests.context.open(history["response"])["value"]["review"])
            gap = saved["primary_gap"]
            if saved["source"] != str(source) or review.verdict not in {"needs_revision", "reject"} or not any(
                issue.model_dump(mode="json") == gap for issue in review.issues
            ):
                raise AuthError("MOTION_RECAPTURE_EVIDENCE_CHANGED", 409)
            saved_feedback = {"primary_gap": gap, "review": review.model_dump(mode="json")}
        if apply_saved or retry_review or source and operation == uuid5(source, "persist-reviewed-board"):
            if not (apply_saved or retry_review) and (
                source != row["execution_event_id"] or row["failure_code"] != "MOTION_EXECUTION_FAILED"
            ):
                raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
            original = await db.scalar(
                text("""SELECT payload_ciphertext FROM creation_lab_trace WHERE id=:source AND run_id=:run
                     AND stage='storyboard_recovery' AND slot='evidence'"""),
                {"source": source, "run": run},
            )
            previous = requests.context.open(original)["value"].get("supersedes_board") if original else None
            if not previous and not (retry_review or apply_saved):
                raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
            pending_board = await db.scalar(
                text("""SELECT trace_id FROM creation_lab_checkpoints WHERE run_id=:run
                    AND stage='storyboard' AND decision IS NULL AND trace_id=:board"""),
                {"run": run, "board": UUID(previous) if previous else None},
            )
            if previous and not pending_board:
                raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
        if (insert or operator_revision) and source and operation and row["state"] == "awaiting_approval":
            current = row["execution_event_id"]
            pending_board = await db.scalar(
                text("""SELECT c.trace_id FROM creation_lab_checkpoints c
                WHERE c.run_id=:run AND c.stage='storyboard' AND c.decision IS NULL
                AND c.trace_id=:board AND (CAST(:source AS uuid)=CAST(:current AS uuid) OR EXISTS (
                    SELECT 1 FROM creation_lab_trace r WHERE r.run_id=c.run_id AND r.id=:current
                    AND r.stage='storyboard_recovery' AND r.effect_id=:source))"""),
                {"run": run, "board": uuid5(current, "board"), "current": current, "source": source},
            )
        if (source and row["execution_event_id"] and row["failure_code"] in {
            "MOTION_VIDEO_KIT_OVERLAY_REQUIRED", "MOTION_VIDEO_READABLE_ACTION_OVERLAY_REQUIRED"
        } and source in {
            uuid5(row["execution_event_id"], "storyboard"), uuid5(row["execution_event_id"], "visual-revision")
        }):
            prior = await db.scalar(text("SELECT payload_ciphertext FROM creation_lab_trace WHERE run_id=:run "
                "AND id=:id AND stage='storyboard_recovery' AND slot='evidence'"),
                {"run": run, "id": row["execution_event_id"]})
            previous = requests.context.open(prior)["value"].get("supersedes_board") if prior else None
            if previous:
                pending_board = await db.scalar(text("SELECT trace_id FROM creation_lab_checkpoints WHERE run_id=:run "
                    "AND stage='storyboard' AND decision IS NULL AND trace_id=:id"), {"run": run, "id": UUID(previous)})
        resumed_direction = (
            source and operation == uuid5(source, "accept-recovered-plan")
            and row["failure_code"] == "MOTION_EDITORIAL_EDL_COSMETIC"
            and row["execution_event_id"]
            and source == uuid5(uuid5(row["execution_event_id"], "visual-revision"), "generate:plan:repair:1")
            and revised_plan is None
        )
        local_direction_retry = (
            source and operation == uuid5(source, "implement-locally-validated-plan")
            and row["failure_code"] == "MOTION_VIDEO_PROGRESSION_REQUIRED"
            and row["execution_event_id"] == resume_id(run, uuid5(source, "accept-recovered-plan"))
        )
        if resumed_direction or local_direction_retry:
            prior = await db.scalar(text("SELECT payload_ciphertext FROM creation_lab_trace WHERE run_id=:run "
                "AND id=:event AND stage='storyboard_recovery' AND slot='evidence'"),
                {"run": run, "event": row["execution_event_id"]})
            prior = requests.context.open(prior)["value"] if prior else {}
            if prior.get("supersedes_board") and prior.get("direction_reference_jpeg"):
                pending_board = await db.scalar(text("SELECT trace_id FROM creation_lab_checkpoints WHERE run_id=:run "
                    "AND stage='storyboard' AND decision IS NULL AND trace_id=:id"),
                    {"run": run, "id": UUID(prior["supersedes_board"])})
                reference = prior["direction_reference_jpeg"]
            if not pending_board:
                raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
        if insert and source and operation and row["failure_code"] == "MOTION_AI_RESPONSE_INVALID":
            previous = await db.scalar(
                text("""SELECT payload_ciphertext FROM creation_lab_trace WHERE run_id=:run
                AND id=:current AND effect_id=:source AND stage='storyboard_recovery' AND slot='evidence'"""),
                {"run": run, "current": row["execution_event_id"], "source": source},
            )
            archived = requests.context.open(previous)["value"] if previous else {}
            previous_insert = archived.get("approved_insert") or {}
            if archived.get("supersedes_board") and previous_insert.get("sha256") != insert["sha256"]:
                pending_board = await db.scalar(
                    text("""SELECT trace_id FROM creation_lab_checkpoints WHERE run_id=:run
                    AND stage='storyboard' AND decision IS NULL AND trace_id=:board"""),
                    {"run": run, "board": UUID(archived["supersedes_board"])},
                )
        if insert and (
            not source
            or not operation
            or revised_plan
            or additional_visual_direction
            or retry_interrupted_plan
            or not pending_board
            and row["failure_code"]
            not in {
                "MOTION_STAGING_REQUIRES_PLAN_REVISION",
                "MOTION_STORYBOARD_VISUAL_REVISION_LIMIT",
                "MOTION_STORYBOARD_REVIEW_INSUFFICIENT",
            }
        ):
            raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
        material_revision = row["failure_code"] == "MOTION_STAGING_REQUIRES_PLAN_REVISION" and not insert
        implementation_revision = row["failure_code"] == "MOTION_PLAN_REVISION_REQUIRED" and revised_plan is not None
        if implementation_revision:
            previous = await db.scalar(
                text(
                    "SELECT payload_ciphertext FROM creation_lab_trace WHERE id=:event AND run_id=:run "
                    "AND effect_id=:source AND stage='storyboard_recovery'"
                ),
                {"run": run, "source": source, "event": row["execution_event_id"]},
            )
            previous_plan = requests.context.open(previous)["value"].get("revised_plan") if previous else None
            if not previous_plan or previous_plan == revision:
                raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
        crop_revision = row["failure_code"] == "MOTION_VIDEO_CROP_UNSAFE" and revised_plan is not None
        saved_auto_plan = (
            row["failure_code"] in {"MOTION_VIDEO_STATE_PROGRESSION_REQUIRED", "MOTION_STAGING_TRANSITION_INVALID"}
            and source is not None
            and row["execution_event_id"]
            and source == uuid5(row["execution_event_id"], "plan")
            and operation == uuid5(source, "accept-recovered-plan")
            and revised_plan is None
        )
        recovered_development = (
            row["failure_code"] == "MOTION_VIDEO_EDITORIAL_DEVELOPMENT_REQUIRED"
            and row["execution_event_id"] == uuid5(run, "motion.requested")
            and source == uuid5(run, "generate:plan:repair:1")
            and operation == uuid5(source, "accept-recovered-plan")
            and revised_plan is None
        )
        saved_auto_plan = saved_auto_plan or recovered_development or resumed_direction or local_direction_retry
        headline_revision = (
            row["failure_code"] == "MOTION_QCR_HEADLINE"
            and row["execution_event_id"]
            and source == uuid5(uuid5(row["execution_event_id"], "plan"), "generate:plan:repair:1")
            and revised_plan is not None
            and operation == uuid5(source, "headline-revision:" + digest(revision))
        )
        plan_revision = (
            material_revision or implementation_revision or crop_revision or saved_auto_plan or headline_revision
        )
        if revised_plan and not (plan_revision and source and operation):
            raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
        if material_revision and not revised_plan:
            raise AuthError("MOTION_STAGING_REQUIRES_PLAN_REVISION", 409)
        if (
            row["state"] not in {"failed", "uncertain"}
            and not pending_board
            or not row["trace_expires_at"]
            or row["trace_expires_at"] <= datetime.now(UTC)
        ):
            raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
        if await db.scalar(
            text("""SELECT EXISTS(SELECT 1 FROM creation_lab_versions WHERE run_id=:run)
            OR EXISTS(SELECT 1 FROM creation_lab_checkpoints WHERE run_id=:run AND stage='storyboard'
                AND trace_id IS DISTINCT FROM CAST(:pending AS uuid))"""),
            {"run": run, "pending": pending_board},
        ):
            raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
        row = await requests.normalized(db, row)
        await requests.current(db, row)
        if operator_revision:
            latest = await db.scalar(
                text("SELECT id FROM creation_lab_effects WHERE run_id=:run AND kind='render' "
                     "ORDER BY created_at DESC, id DESC LIMIT 1"),
                {"run": run},
            )
            if source != latest:
                raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
        interrupted_capture = False
        if row["failure_code"] == "CREATION_LAB_EXECUTION_INTERRUPTED" and source is not None:
            interrupted_capture = bool(await db.scalar(
                text("SELECT EXISTS(SELECT 1 FROM creation_lab_trace WHERE run_id=:run AND id=:event "
                     "AND effect_id=:source AND stage='storyboard_recovery' AND slot='evidence')"),
                {"run": run, "event": row["execution_event_id"], "source": source},
            ))
        receipts = (
            await db.execute(
                text("""SELECT e.id,e.request_hash,t.payload_ciphertext FROM creation_lab_effects e
            JOIN creation_lab_trace t ON t.run_id=e.run_id AND t.effect_id=e.id AND t.slot='request'
            WHERE e.run_id=:run AND ((:retry AND e.kind='generate' AND e.provider='openai'
            AND ((:quota AND e.state='received') OR (NOT :quota AND e.state='uncertain'))
            AND NOT EXISTS(SELECT 1 FROM creation_lab_effects newer WHERE newer.run_id=e.run_id
                AND newer.created_at>e.created_at))
            OR (:plan_failure AND e.kind='generate' AND e.state='received'
            AND e.provider IS NOT NULL)
            OR (NOT :retry AND NOT :plan_failure AND e.kind='render' AND (e.state='received' OR
            (:local_failure AND e.state='claimed' AND e.provider IS NULL AND e.reserved_usd_micros=0))))
            AND (CAST(:source AS uuid) IS NULL OR e.id=:source) ORDER BY e.created_at DESC"""),
                {
                    "run": run,
                    "source": source,
                    "retry": retry_interrupted_plan,
                    "quota": row["failure_code"] in {"MOTION_AI_HTTP_FAILED", "MOTION_AI_CREDITS_EXHAUSTED"},
                    "plan_failure": plan_revision or row["failure_code"] == "MOTION_VIDEO_CROP_UNSAFE",
                    "local_failure": bool(qualified) or interrupted_capture or row["failure_code"]
                    in {
                        "MOTION_VIDEO_KIT_OVERLAY_REQUIRED",
                        "MOTION_VIDEO_READABLE_ACTION_OVERLAY_REQUIRED",
                    }
                    or (
                        row["failure_code"] in {
                            "MOTION_RENDER_EXECUTION_FAILED", "MOTION_RENDER_BROWSER_TIMEOUT",
                            "MOTION_VIDEO_UNPLANNED_OVERLAY",
                        }
                        and source is not None
                        and row["execution_event_id"]
                        and source in {row["execution_event_id"], uuid5(row["execution_event_id"], "storyboard")}
                    ),
                },
            )
        ).mappings()
        for receipt in receipts:
            packet = requests.context.open(receipt["payload_ciphertext"])["value"]
            if qualified and receipt["request_hash"] != qualified["request_hash"]:
                raise AuthError("MOTION_RECAPTURE_INPUT_CHANGED", 409)
            if digest(packet) != receipt["request_hash"]:
                continue
            if retry_interrupted_plan:
                if row["failure_code"] in {"MOTION_AI_HTTP_FAILED", "MOTION_AI_CREDITS_EXHAUSTED"}:
                    stored = await db.scalar(
                        text(
                            "SELECT payload_ciphertext FROM creation_lab_trace "
                            "WHERE run_id=:run AND effect_id=:source AND slot='response'"
                        ),
                        {"run": run, "source": source},
                    )
                    if not stored or not credit_rejection(requests.context.open(stored)["value"]):
                        continue
                document = json.loads(packet["payload"]["input"][0]["content"][0]["text"])
                if document.get("construction_stage") == "plan":
                    break
                continue
            if plan_revision or row["failure_code"] == "MOTION_VIDEO_CROP_UNSAFE":
                document = json.loads(packet["payload"]["input"][0]["content"][0]["text"])
                if document.get("construction_stage") != "plan":
                    continue
                ct = await db.scalar(
                    text(
                        "SELECT payload_ciphertext FROM creation_lab_trace "
                        "WHERE run_id=:run AND effect_id=:effect AND slot='response'"
                    ),
                    {"run": run, "effect": receipt["id"]},
                )
                result = requests.context.open(ct)["value"] if ct else {}
                if not result.get("construction_plan"):
                    continue
                from app.services.motion_staging import require_staging_materials

                original = MotionConstructionPlan.model_validate(result["construction_plan"])
                if revised_plan:
                    from app.services.motion_plan_repair import validate_construction_gates

                    if original.audio != revised_plan.audio or original.illustrations != revised_plan.illustrations:
                        raise AuthError("MOTION_RECAPTURE_INPUT_CHANGED", 409)
                    validate_construction_gates(
                        revised_plan,
                        document["authorized_context"],
                        duration_ms=document["authorized_context"]["output"]["duration_ms"],
                        asset_ids={a["id"] for a in document["assets"]}
                        | {a.asset_id for a in revised_plan.illustrations},
                    )
                if recovered_development:
                    from app.services.motion_plan_repair import validate_construction_gates

                    validate_construction_gates(
                        original, document["authorized_context"],
                        duration_ms=document["authorized_context"]["output"]["duration_ms"],
                        asset_ids={a["id"] for a in document["assets"]} | {a.asset_id for a in original.illustrations},
                    )
                if not saved_auto_plan:
                    require_staging_materials(revised_plan or original, document["authorized_context"])
                break
            if packet.get("purpose") == "storyboard":
                if text_adjustments:
                    adjust_overlay_text(
                        HTMLMotionComposition.model_validate(packet["composition"]),
                        packet["recovery_context"],
                        text_adjustments,
                    )
                if insert and row["failure_code"] == "MOTION_STORYBOARD_REVIEW_INSUFFICIENT":
                    old = (packet.get("recovery_context") or {}).get("approved_visual_insert")
                    if not old or old["sha256"] == insert["sha256"] or receipt["id"] != row["execution_event_id"]:
                        raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
                if operation == uuid5(receipt["id"], "resample-approved-insert"):
                    from app.services.motion_storyboard_frames import storyboard_moments

                    context = packet.get("recovery_context") or {}
                    if row["failure_code"] != "MOTION_STORYBOARD_REVIEW_INSUFFICIENT" or not context.get(
                        "approved_visual_insert"
                    ):
                        raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
                    if reading_evidence:
                        from app.services.motion_reading_evidence import verify_reading_evidence

                        verify_reading_evidence(reading_evidence)
                        context = {**context, "measured_cta": reading_evidence}
                    moments = storyboard_moments(HTMLMotionComposition.model_validate(packet["composition"]), context)
                    if [m["frame_index"] for m in moments] == [m["frame_index"] for m in packet["moments"]]:
                        raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
                if apply_saved:
                    from app.services.motion_storyboards import require_visual_revision_round

                    if authorize_second_visual_round:
                        if row["max_corrections"] != 1 or packet.get("visual_round") != 1:
                            raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
                    else:
                        require_visual_revision_round(row, packet.get("visual_round", row["max_corrections"]))
                if operator_revision and packet.get("visual_round", 0) >= row["max_corrections"]:
                    raise AuthError("MOTION_STORYBOARD_VISUAL_REVISION_LIMIT", 409)
                if additional_visual_direction and not operator_revision and packet.get("visual_round") != 1:
                    raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
                break
        else:
            raise AuthError("CREATION_LAB_RECOVERY_SOURCE_MISSING", 409)
        await db.execute(
            text("""INSERT INTO creation_lab_trace(id,run_id,effect_id,stage,slot,payload_ciphertext)
            VALUES(:id,:run,:source,'storyboard_recovery','evidence',:value)"""),
            {
                "id": event,
                "run": run,
                "source": receipt["id"],
                "value": requests.context.seal(
                    {
                        "value": {
                            **(
                                {
                                    "approved_insert": insert,
                                    "approved_insert_bytes": base64.b64encode(approved_insert[0]).decode(),
                                }
                                if approved_insert
                                else {}
                            ),
                            "direction_reference_jpeg": reference,
                            "reading_evidence": reading_evidence,
                            "text_adjustments": text_adjustments,
                            "retry_interrupted_plan": retry_interrupted_plan,
                            "revised_plan": revision,
                            "additional_visual_direction": additional_visual_direction,
                            "prior_state": row["state"],
                            "supersedes_board": str(pending_board) if pending_board else None,
                            "prior_failure": row["failure_code"],
                            **({"qualified_revision": qualified} if qualified else {}),
                            **({"authorize_second_visual_round": True} if authorize_second_visual_round else {}),
                            **({"validated_feedback": saved_feedback, "review_event": str(prior)} if apply_saved else {}),
                            "source_hash": receipt["request_hash"],
                        }
                    }
                ),
            },
        )
        await requests.execution.event(db, run, uuid5(event, "queued"), "run.recovery_requested", event)
        await db.execute(
            text("""UPDATE creation_lab_runs SET state='queued',execution_token=NULL,execution_event_id=:event,
            finished_at=NULL,failure_code=NULL WHERE id=:run"""),
            {"run": run, "event": event},
        )
        await _event(db, row["tenant_id"], row["business_id"], actor, run, "creation_lab.requested", event_id=event)
        return {"event_id": event, "source_effect_id": receipt["id"], "state": "queued"}


async def resume_storyboard(runner, event):
    requests = runner.requests
    run, actor = requests.run_id, UUID(event.actor_id)
    key = UUID(event.event_id)
    async with requests.database.transaction(ZERO, actor) as db:
        row = await requests.execution.guard(db, actor, run, "admin.creation_lab.storyboard.restore")
        if row["state"] != "queued" or row["execution_event_id"] != key:
            return "already_claimed"
        row = await requests.normalized(db, row)
        await requests.current(db, row)
        source = await db.scalar(
            text("SELECT effect_id FROM creation_lab_trace WHERE id=:id AND run_id=:run"), {"id": key, "run": run}
        )
        checkpoints = runner.checkpoints()
        effect = await checkpoints.effect(db, row, source)
        local_render = (
            effect
            and effect["kind"] == "render"
            and effect["state"] == "claimed"
            and (effect["provider"] is None and effect["reserved_usd_micros"] == 0)
        )
        retry_plan = bool(
            effect
            and effect["kind"] == "generate"
            and effect["state"] in {"uncertain", "received"}
            and key == resume_id(run, uuid5(source, "authorized-plan-retry"))
        )
        if not effect or (effect["state"] != "received" and not local_render and not retry_plan):
            raise AuthError("CREATION_LAB_RECOVERY_SOURCE_MISSING", 409)
        packet = requests.context.open(effect["request_ciphertext"])
        saved_plan = None
        if effect["request_hash"] != digest(packet):
            raise AuthError("MOTION_RECAPTURE_EVIDENCE_CHANGED", 409)
        if effect["kind"] == "generate":
            if not retry_plan:
                output = requests.context.open(effect["response_ciphertext"])
                saved_plan = MotionConstructionPlan.model_validate(output["construction_plan"])
            model_input = json.loads(packet["payload"]["input"][0]["content"][0]["text"])
            if model_input.get("construction_stage") != "plan":
                raise AuthError("CREATION_LAB_RECOVERY_SOURCE_MISSING", 409)
            context = model_input["authorized_context"]
            assets = [{"id": a["id"], "sha256": a["sha256"]} for a in model_input["assets"]]
        elif packet.get("purpose") == "storyboard":
            context = packet.get("recovery_context")
            assets = packet["assets"]
        else:
            raise AuthError("MOTION_RECAPTURE_EVIDENCE_CHANGED", 409)
        if context is None:
            review = await checkpoints.effect(db, row, uuid5(source, "visual-review"))
            if not review or not review["request_ciphertext"]:
                raise AuthError("CREATION_LAB_RECOVERY_SOURCE_MISSING", 409)
            wire = requests.context.open(review["request_ciphertext"])
            if digest(wire) != review["request_hash"]:
                raise AuthError("MOTION_RECAPTURE_EVIDENCE_CHANGED", 409)
            context = json.loads(wire["payload"]["input"][0]["content"][0]["text"])["authorized_context"]
        prior_evaluation = None
        prior_round = row["max_corrections"]
        recovery = await db.scalar(
            text("SELECT payload_ciphertext FROM creation_lab_trace WHERE id=:id AND run_id=:run"),
            {"id": key, "run": run},
        )
        evidence = requests.context.open(recovery)["value"]
        revised = evidence.get("revised_plan")
        if revised:
            if not saved_plan or evidence["source_hash"] != effect["request_hash"]:
                raise AuthError("MOTION_RECAPTURE_EVIDENCE_CHANGED", 409)
            saved_plan = MotionConstructionPlan.model_validate(revised)
        if evidence.get("reading_evidence"):
            context = {**context, "measured_cta": evidence["reading_evidence"]}
        insert = evidence.get("approved_insert")
        additional_direction = evidence.get("additional_visual_direction")
        operator_revision = bool(additional_direction and key == resume_id(run, uuid5(
            source, "operator-storyboard-revision:" + digest(additional_direction)
        )))
        archived_insert = context.get("approved_visual_insert") if packet.get("purpose") == "storyboard" else None
        resample = (
            archived_insert
            and evidence["prior_failure"] == "MOTION_STORYBOARD_REVIEW_INSUFFICIENT"
            and key == resume_id(run, uuid5(source, "resample-approved-insert"))
        )
        stored_review = None
        persist_reviewed = key == resume_id(run, uuid5(source, "persist-reviewed-board"))
        first_retry = resume_id(run, uuid5(source, "authorized-review-retry"))
        funded_retry = key == resume_id(run, uuid5(source, "funded-review-retry"))
        repeatability_review = key == resume_id(run, uuid5(source, "review-recapture-evidence"))
        cut_review = key == resume_id(run, uuid5(source, "review-cut-neighbors"))
        retry_review = key == first_retry or funded_retry or repeatability_review or cut_review
        repeatability = None
        if retry_review or persist_reviewed or key == resume_id(run, uuid5(source, "revalidate-visual-review")):
            reviewed_operation = first_retry if funded_retry else source
            if repeatability_review:
                reviewed_operation = resume_id(run, uuid5(source, "funded-review-retry"))
            if cut_review:
                reviewed_operation = resume_id(run, uuid5(source, "review-recapture-evidence"))
            review = await checkpoints.effect(db, row, uuid5(reviewed_operation, "visual-review"))
            expected_failure = "MOTION_EXECUTION_FAILED" if persist_reviewed else "MOTION_AI_RESPONSE_INVALID"
            if repeatability_review:
                expected_failure = "MOTION_STORYBOARD_REVIEW_INSUFFICIENT"
            elif retry_review and not cut_review:
                expected_failure = "MOTION_AI_CREDITS_EXHAUSTED" if funded_retry else "MOTION_AI_STREAM_INCOMPLETE"
            if (
                evidence["prior_failure"] != expected_failure
                or effect["kind"] != "render"
                or not review
                or review["state"] != ("uncertain" if key == first_retry else "received")
                or review["kind"] != "review"
            ):
                raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
            signed = requests.context.open(review["request_ciphertext"])
            if digest(signed) != review["request_hash"] or evidence["source_hash"] != effect["request_hash"]:
                raise AuthError("MOTION_RECAPTURE_EVIDENCE_CHANGED", 409)
            result = requests.context.open(effect["response_ciphertext"])
            response = {} if retry_review else requests.context.open(review["response_ciphertext"])
            if repeatability_review or cut_review:
                archived = await db.scalar(text("SELECT payload_ciphertext FROM creation_lab_trace WHERE "
                    "run_id=:run AND id=:id AND stage='storyboard_recovery' AND slot='evidence'"),
                    {"run": run, "id": source})
                proof = requests.context.open(archived)["value"].get("qualified_revision") if archived else None
                if not proof or proof["composition_hash"] != digest(packet["composition"]) or proof["frames"] != result["frames"]:
                    raise AuthError("MOTION_RECAPTURE_EVIDENCE_CHANGED", 409)
                repeatability = {"matching_frames": result["frames"], "independent_browser_captures": 2,
                                 "sample_order": "chronological", "composition_sha256": proof["composition_hash"]}
            stored_review = (
                None if retry_review else MotionReview.model_validate(response["review"])
                if persist_reviewed
                else completed_review_text(response),
                replace(reviewed_frames(signed["payload"], result["frames"]), diagnostics=result["diagnostics"]),
            )
        if (
            additional_direction and not operator_revision
            or not operator_revision and not resample and not retry_review
            and not insert
            and evidence["prior_failure"]
            in {
                "MOTION_STORYBOARD_REVIEW_INSUFFICIENT",
                "MOTION_RECAPTURE_EVIDENCE_CHANGED",
            }
        ):
            review = await checkpoints.effect(db, row, uuid5(source, "visual-review"))
            if not review or review["state"] != "received" or not review["response_ciphertext"]:
                raise AuthError("CREATION_LAB_RECOVERY_SOURCE_MISSING", 409)
            signed = requests.context.open(review["request_ciphertext"])
            if digest(signed) != review["request_hash"]:
                raise AuthError("MOTION_RECAPTURE_EVIDENCE_CHANGED", 409)
            prior_evaluation = (
                MotionReview.model_validate(requests.context.open(review["response_ciphertext"])["review"]),
                reviewed_frames(signed["payload"], requests.context.open(effect["response_ciphertext"])["frames"]),
            )
            # Historical first captures recovered from a local logo failure predate visual_round.
            first = uuid5(row["operation_id"], "storyboard:0")
            parent = await db.scalar(
                text(
                    "SELECT effect_id FROM creation_lab_trace WHERE id=:id AND run_id=:run "
                    "AND stage='storyboard_recovery'"
                ),
                {"id": source, "run": run},
            )
            prior_round = packet.get("visual_round", 0 if source == first or parent == first else prior_round)
        token = uuid4()
        await db.execute(
            text("UPDATE creation_lab_runs SET state='running',execution_token=:token WHERE id=:run"),
            {"run": run, "token": token},
        )
    try:
        prepared = await runner.inputs.prepare(requests.context.open(row["snapshot_ciphertext"]))
        prepared = await MotionMusic(runner.effects).prepare(row, token, prepared, restore=True)
        prepared = await MotionStock(runner.effects).prepare(row, token, prepared, restore=True)
        prepared = await MotionPersonMask(runner.effects).prepare(row, token, prepared, restore=True)
        if archived_insert:
            from app.services.motion_approved_insert import restore_insert

            prepared = await restore_insert(requests, row, prepared, archived_insert)
        if assets != [{"id": a.id, "sha256": a.sha256} for a in prepared.assets]:
            raise AuthError("MOTION_RECAPTURE_INPUT_CHANGED", 409)
        from app.services.motion_illustrations import MotionIllustrations

        if saved_plan and evidence.get("supersedes_board") and evidence.get("direction_reference_jpeg"):
            row = {**row, "supersedes_board": UUID(evidence["supersedes_board"])}
            context = {**context, "operator_reference_jpeg": evidence["direction_reference_jpeg"]}
        local_direction_retry = key == resume_id(run, uuid5(source, "implement-locally-validated-plan"))
        if retry_plan or (saved_plan and (local_direction_retry or key == resume_id(run, uuid5(source, "accept-recovered-plan")))):
            from app.services.motion_construction import accept_construction_plan, construction_job, implement_motion

            prepared = replace(
                prepared,
                context=context,
                duration_ms=context["output"]["duration_ms"],
                soundtrack=context.get("authorized_soundtrack"),
            )
            operation = uuid5(key, "plan") if retry_plan else source
            if retry_plan:
                job = replace(construction_job(row, prepared), operation_id=operation, single_response=True)
                response = await runner.effects.model(row, token, runner.provider, job)
                saved_plan = response.construction_plan
            if saved_plan is None or saved_plan.audio.model_dump(mode="json") != prepared.audio:
                raise AuthError("MOTION_PLANNING_RESULT_INVALID", 409)
            scoped = {**row, "operation_id": operation}
            if context.get("request", {}).get("automatic_plan") and context["request"].get("storyboard"):
                illustrations = MotionIllustrations(runner.effects, runner.store, runner.illustration_provider)
                if local_direction_retry or row.get("supersedes_board"):
                    from app.services.motion_construction import generate_implementation

                    scoped = {**row, "operation_id": key}
                    validated = await accept_construction_plan(
                        runner.effects, runner.provider, scoped, token, prepared, saved_plan, allow_replan=False
                    )
                    prepared, composition = await generate_implementation(
                        runner.effects, runner.provider, scoped, token, prepared, validated, illustrations
                    )
                else:
                    prepared, composition = await implement_motion(
                        runner.effects, runner.provider, scoped, token, prepared, saved_plan, illustrations
                    )
                await runner.storyboards().capture(
                    row,
                    token,
                    prepared,
                    composition,
                    runner.renderer,
                    runner.effects,
                    provider=runner.provider,
                    illustrations=illustrations,
                    capture_id=uuid5(key, "storyboard"),
                    visual_round=row["max_corrections"] if row.get("supersedes_board") else 0,
                )
                return "awaiting_storyboard"
            plan = await accept_construction_plan(runner.effects, runner.provider, scoped, token, prepared, saved_plan)
            from app.services.motion_plan_repair import validate_construction_gates

            validate_construction_gates(
                plan,
                context,
                duration_ms=prepared.duration_ms,
                asset_ids={a.id for a in prepared.assets} | {a.asset_id for a in plan.illustrations},
            )
            await checkpoints.capture(
                row, token, "plan", prepared, plan, runner.effects, recovery_model_operation=operation
            )
            return "awaiting_plan"
        if not saved_plan and [
            packet["movement_runtime_sha256"],
            packet["element_runtime_sha256"],
        ] != [movement_hash(prepared.context), elements_hash(prepared.context)]:
            raise AuthError("MOTION_RECAPTURE_INPUT_CHANGED", 409)

        first_capture = local_render and source == uuid5(row["operation_id"], "storyboard:0")
        illustrations = MotionIllustrations(runner.effects, runner.store, runner.illustration_provider)
        if saved_plan:
            from app.services.motion_construction import generate_implementation
            from app.services.motion_plan_repair import repair_construction_plan, validate_construction_gates

            prepared = replace(
                prepared,
                context=context,
                duration_ms=context["output"]["duration_ms"],
                soundtrack=context.get("authorized_soundtrack"),
            )
            plan = saved_plan
            for code in ("MOTION_VIDEO_CROP_UNSAFE", "MOTION_VIDEO_EDL_COSMETIC"):
                try:
                    validate_construction_gates(
                        plan, context, duration_ms=prepared.duration_ms, asset_ids={a.id for a in prepared.assets}
                    )
                    break
                except AuthError as exc:
                    if exc.code != code:
                        raise
                plan, receipt = repair_construction_plan(plan, context, code)
                if not isinstance(plan, MotionConstructionPlan):
                    raise AuthError(code, 409)
                op = uuid5(key, code)
                await runner.effects.claim(row, token, op, "correct", receipt.as_payload())
                await runner.effects.received(row, token, op, {"status": "repaired"}, 0)
            validate_construction_gates(
                plan, context, duration_ms=prepared.duration_ms, asset_ids={a.id for a in prepared.assets}
            )
            prepared, composition = await generate_implementation(
                runner.effects,
                runner.provider,
                row,
                token,
                prepared,
                plan,
                illustrations,
                implementation_operation=uuid5(key, "implement-revision")
                if revised
                else uuid5(source, "implement-repaired-crop"),
            )
        else:
            composition = HTMLMotionComposition.model_validate(packet["composition"])
            if evidence.get("text_adjustments"):
                composition = adjust_overlay_text(composition, context, evidence["text_adjustments"])
            prepared = replace(
                prepared, context={**prepared.context, **context}, duration_ms=composition.motion_plan.duration_ms
            )
        if evidence.get("supersedes_board"):
            row = {**row, "supersedes_board": UUID(evidence["supersedes_board"])}
        if feedback := evidence.get("validated_feedback"):
            second_round = evidence.get("authorize_second_visual_round") is True
            action = "apply-saved-review:round-2" if second_round else "apply-saved-review"
            if second_round and evidence["prior_failure"] == "MOTION_IMPLEMENTATION_MATERIAL_CHANGED":
                action = "apply-saved-review:restore-materials"
            if second_round and evidence["prior_failure"] == "MOTION_PLAN_REVISION_REQUIRED":
                action = "apply-saved-review:restore-base"
            if second_round and evidence["prior_failure"] == "MOTION_QUALITY_HISTORICAL_CONTEXT_FORBIDDEN":
                action = "apply-saved-review:bounded-repair"
            if key != resume_id(run, uuid5(source, action)) or evidence["source_hash"] != digest(packet):
                raise AuthError("MOTION_RECAPTURE_EVIDENCE_CHANGED", 409)
            if second_round:
                if row["max_corrections"] != 1 or packet.get("visual_round") != 1:
                    raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
                row = {**row, "max_corrections": 2}
            await runner.storyboards().revise_storyboard(
                row, token, prepared, composition, runner.renderer, runner.effects, runner.provider,
                illustrations, key, packet.get("visual_round", prior_round), feedback,
            )
            return "awaiting_storyboard"
        if operator_revision:
            if evidence.get("direction_reference_jpeg"):
                prepared = replace(prepared, context={**prepared.context,
                    "operator_reference_jpeg": evidence["direction_reference_jpeg"]})
            await runner.storyboards().revise_storyboard(
                row, token, prepared, composition, runner.renderer, runner.effects, runner.provider,
                illustrations, key, packet.get("visual_round", 0),
                {"operator_direction": additional_direction, "primary_gap": {
                    "problem": additional_direction, "correction": additional_direction,
                    "repair_kind": "direction",
                }},
            )
            return "awaiting_storyboard"
        if stored_review:
            from app.services.motion_storyboard_frames import storyboard_moments
            from app.services.motion_storyboard_review import review_storyboard

            review_text, rendered = stored_review
            boards = runner.storyboards()
            moments = storyboard_moments(composition, context)
            if list(moments) != packet["moments"]:
                raise AuthError("MOTION_RECAPTURE_EVIDENCE_CHANGED", 409)
            boards.validate_frames(rendered, moments)
            review_frames = rendered
            if cut_review:
                from app.services.motion_cut_evidence import supplement_cut_frames
                review_frames = await supplement_cut_frames(
                    row, token, prepared, composition, rendered, runner.effects, runner.renderer, key
                )
                if review_frames is rendered:
                    raise AuthError("MOTION_RECAPTURE_EVIDENCE_CHANGED", 409)
            feedback = await review_storyboard(
                row,
                token,
                prepared,
                composition,
                review_frames,
                runner.effects,
                runner.provider,
                key if retry_review else source,
                recapture_evidence=repeatability,
                saved_review_text=review_text if isinstance(review_text, str) else None,
                saved_review=review_text if isinstance(review_text, MotionReview) else None,
            )
            if feedback is not None:
                if retry_review:
                    # Keep the diagnosis even when the shared round or budget gate stops the repair.
                    await requests.execution.evidence(
                        actor, run, token, uuid5(key, "review-feedback"), "storyboard_recovery",
                        {"source": str(source), "primary_gap": feedback["primary_gap"]},
                    )
                await boards.revise_storyboard(
                    row, token, prepared, composition, runner.renderer, runner.effects, runner.provider,
                    illustrations, key, packet.get("visual_round", prior_round), feedback,
                )
                return "awaiting_storyboard"
            await boards.persist_reviewed_frames(
                row,
                token,
                prepared,
                composition,
                runner.effects,
                key,
                packet.get("visual_round", prior_round),
                moments,
                rendered,
            )
            return "awaiting_storyboard"
        if insert:
            from app.services.motion_approved_insert import restore_insert

            if archived_insert:
                prepared = replace(
                    prepared, assets=tuple(a for a in prepared.assets if a.id != archived_insert["asset_id"])
                )
            prepared = await restore_insert(requests, row, prepared, insert)
        if prior_evaluation:
            from app.services.motion_storyboard_review import review_storyboard

            saved, evidence = prior_evaluation
            feedback = await review_storyboard(
                row, token, prepared, composition, evidence, runner.effects, runner.provider, source, saved_review=saved
            )
            if feedback is None:
                raise AuthError("CREATION_LAB_RECOVERY_INELIGIBLE", 409)
            if additional_direction:
                feedback["operator_direction"] = additional_direction
                row = {**row, "max_corrections": 2}
            await runner.storyboards().revise_storyboard(
                row,
                token,
                prepared,
                composition,
                runner.renderer,
                runner.effects,
                runner.provider,
                illustrations,
                source,
                prior_round,
                feedback,
            )
            return "awaiting_storyboard"
        renderer = runner.renderer
        if qualification := evidence.get("qualified_revision"):
            from app.services.creation_lab_qualified_revision import revise_titles
            from app.services.motion_storyboard_recapture import VerifiedRecaptureRenderer

            if qualification["request_hash"] != digest(packet) or key != resume_id(
                run, uuid5(source, "qualified-revision:" + digest(qualification))
            ):
                raise AuthError("MOTION_RECAPTURE_EVIDENCE_CHANGED", 409)
            composition = revise_titles(packet, qualification["spec"])
            if digest(composition.model_dump(mode="json")) != qualification["composition_hash"]:
                raise AuthError("MOTION_RECAPTURE_INPUT_CHANGED", 409)
            renderer = VerifiedRecaptureRenderer(renderer, qualification["frames"])
        await runner.storyboards().capture(
            row,
            token,
            prepared,
            composition,
            renderer,
            runner.effects,
            provider=runner.provider,
            capture_id=key,
            visual_round=(
                packet.get("visual_round", 0 if first_capture else prior_round) if local_render or qualification else prior_round
            ),
            illustrations=illustrations,
        )
        return "awaiting_storyboard"
    except Exception as exc:
        await runner.fail(row, token, getattr(exc, "code", "MOTION_EXECUTION_FAILED"))
        raise


def completed_review_text(receipt):
    try:
        if receipt["error_code"] != "MOTION_AI_RESPONSE_INVALID":
            raise ValueError
        response = json.loads(base64.b64decode(receipt["raw_response_base64"], validate=True))
        if response["status"] != "completed":
            raise ValueError
        [text] = [
            part["text"]
            for item in response["output"]
            for part in item.get("content", [])
            if part["type"] == "output_text"
        ]
        if not isinstance(text, str) or not text:
            raise ValueError
        return text
    except (KeyError, TypeError, ValueError):
        raise AuthError("MOTION_RECAPTURE_EVIDENCE_CHANGED", 409) from None


def reviewed_frames(payload, manifest):
    """Restore exactly the PNGs sent to the critic, in the order attested by the render receipt."""
    frames = []
    content = payload["input"][0]["content"]
    for label, image in zip(content, content[1:], strict=False):
        if label.get("type") != "input_text" or image.get("type") != "input_image":
            continue
        try:
            meta = json.loads(label["text"])
        except ValueError:
            continue
        if not isinstance(meta, dict) or meta.get("version") != "current":
            continue
        prefix = "data:image/png;base64,"
        if not image["image_url"].startswith(prefix):
            raise AuthError("MOTION_RECAPTURE_EVIDENCE_CHANGED", 409)
        png = base64.b64decode(image["image_url"][len(prefix) :], validate=True)
        if hashlib.sha256(png).hexdigest() != meta["sha256"]:
            raise AuthError("MOTION_RECAPTURE_EVIDENCE_CHANGED", 409)
        ms = meta["at_ms"]
        frames.append(RenderedFrame(ms, png, meta["sha256"], round(ms * 30 / 1000)))
    if not frames or [{"ms": f.ms, "sha256": f.sha256} for f in frames] != manifest:
        raise AuthError("MOTION_RECAPTURE_EVIDENCE_CHANGED", 409)
    return RenderedMotion(b"", "", tuple(frames), {})
