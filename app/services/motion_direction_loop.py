"""B1/Gauntlet-lite: blind critic evidence → gap #1 → bounded direction replan."""

from dataclasses import replace
from typing import TYPE_CHECKING, Any
from uuid import UUID, uuid5

from app.adapters.motion_inputs import PreparedMotionInput
from app.schemas.motion_production import HTMLMotionComposition, MotionReview
from app.services.auth import AuthError

if TYPE_CHECKING:
    from app.services.motion_orchestrator import MotionOrchestrator

# Quality iteration ceilings remain separate from the hard per-run budget.
DIRECTION_LOOP_SIZES = {"S": 2, "M": 4, "L": 8}

DIRECTION_LOOP_CONTRACT = {
    "version": "motion-direction-loop-v2",
    "size": "S",
    "max_replans": 2,
    "rules": "Critic cego: só frames amostrados, plano e checks medidos — nunca raciocínio/CoT do builder "
    "nem HTML como prova. REJECTED com repair_kind direction|material major → corrigir apenas o gap #1 "
    "(primeiro issue por severidade e at_ms). Teto S/M/L = max_replans (S=2, M=4, L=8); plateau ou "
    "esgotamento do teto → MOTION_PLAN_REVISION_LIMIT. Registrar evidência e motivo. Não trocar kit/brief.",
}


def priority_gap(review: MotionReview) -> dict[str, Any] | None:
    """Gauntlet: one primary gap — highest severity, then earliest at_ms."""
    rank = {"blocking": 0, "major": 1, "minor": 2}
    candidates = [i for i in review.issues if i.repair_kind in {"direction", "material"} and i.severity != "minor"]
    if not candidates:
        return None
    chosen = sorted(candidates, key=lambda i: (rank.get(i.severity, 9), i.at_ms, i.problem))[0]
    return chosen.model_dump(mode="json")


async def replan_direction(
    runner: "MotionOrchestrator",
    row: dict[str, Any],
    token: UUID,
    prepared: PreparedMotionInput,
    review: MotionReview,
    *,
    number: int,
    replans: int,
    mp4_sha256: str,
) -> tuple[PreparedMotionInput, HTMLMotionComposition]:
    contract = prepared.context.get("direction_loop_contract")
    if contract is None or prepared.context.get("request", {}).get("review_checkpoints"):
        raise AuthError("MOTION_PLAN_REVISION_REQUIRED", 409)
    size = contract.get("size", "S")
    max_replans = int(contract.get("max_replans") or DIRECTION_LOOP_SIZES.get(size, 1))
    if (
        contract.get("version") not in {"motion-direction-loop-v1", "motion-direction-loop-v2"}
        or max_replans < 1
        or size not in DIRECTION_LOOP_SIZES
    ):
        raise AuthError("MOTION_DIRECTION_LOOP_INVALID", 409)
    if replans >= max_replans or number >= row["max_corrections"]:
        raise AuthError("MOTION_PLAN_REVISION_LIMIT", 409)
    reserve = runner.requests.settings.motion_ai_reservation_usd_micros
    if not await runner.effects.capacity(row, token, 3 * reserve):
        raise AuthError("MOTION_PLAN_REVISION_BUDGET_REQUIRED", 409)
    operation = uuid5(row["operation_id"], f"direction-replan:{replans + 1}")
    gap = priority_gap(review)
    if gap is None:
        raise AuthError("MOTION_PLAN_REVISION_EVIDENCE_REQUIRED", 409)
    evidence = {
        "purpose": "direction_replan",
        "round": replans + 1,
        "mp4_sha256": mp4_sha256,
        "gap_index": 1,
        "issues": [gap],
        "creative_brief_sha256": prepared.context["creative_brief_sha256"],
        "blind_critic": True,
    }
    await runner.effects.claim(row, token, operation, "correct", evidence)
    await runner.effects.received(row, token, operation, {"status": "replanning", **evidence}, 0)
    planning = direction_replan_input(prepared, evidence)
    return await runner.construct({**row, "operation_id": operation}, token, planning)


def direction_replan_input(prepared: PreparedMotionInput, evidence: dict[str, Any]) -> PreparedMotionInput:
    context = {**prepared.context, "direction_feedback": evidence}
    duration = context["source"]["duration_ms"]
    context["output"] = {**context["output"], "duration_ms": duration}
    context["authorized_soundtrack"] = context.get("video_audio_base", context.get("authorized_soundtrack"))
    context.pop("video_audio_edl", None)
    return replace(prepared, context=context, duration_ms=duration, soundtrack=context["authorized_soundtrack"])
    # Same run/fence/budget; only effect identities change. No row lock is held during generation.
