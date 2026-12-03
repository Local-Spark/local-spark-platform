"""Two bounded, durable completions; never retries an incomplete or uncertain response."""

from dataclasses import replace
from typing import Any
from uuid import UUID, uuid5

from app.adapters.motion_inputs import PreparedMotionInput
from app.schemas.motion_production import HTMLMotionComposition, MotionConstructionPlan
from app.services.auth import AuthError
from app.services.motion_effects import MotionEffects
from app.services.motion_generation import asset_informed_enabled, staged_generation_enabled
from app.services.motion_illustrations import MotionIllustrations, validate_declarations
from app.services.motion_learning import learning_enabled, propose_lesson, scope_for_code
from app.services.motion_materials import prepare_implementation_materials
from app.services.motion_plan_repair import (
    MAX_LOCAL_REPAIRS,
    PlanRepairReceipt,
    classify,
    raise_repair_exhausted,
    repair_construction_plan,
    repair_enabled,
    replan_feedback,
    validate_construction_gates,
)
from app.services.motion_planned_type import validate_planned_type
from app.services.motion_protocols import MotionModelProvider, MotionModelRequest
from app.services.motion_quality import require_quality_readiness
from app.services.motion_sound_library import apply_planned_sound
from app.services.motion_staging import require_staging_materials


async def construct_motion(
    effects: MotionEffects,
    provider: MotionModelProvider,
    row: dict[str, Any],
    token: UUID,
    prepared: PreparedMotionInput,
) -> HTMLMotionComposition:
    if asset_informed_enabled(prepared.context):
        raise AuthError("MOTION_IMPLEMENTATION_MATERIAL_RESOLVER_REQUIRED", 409)
    _, composition = await _construct_motion(effects, provider, row, token, prepared, None)
    return composition


async def construct_motion_with_assets(
    effects: MotionEffects,
    provider: MotionModelProvider,
    row: dict[str, Any],
    token: UUID,
    prepared: PreparedMotionInput,
    illustrations: MotionIllustrations,
) -> tuple[PreparedMotionInput, HTMLMotionComposition]:
    return await _construct_motion(effects, provider, row, token, prepared, illustrations)


async def _construct_motion(
    effects: MotionEffects,
    provider: MotionModelProvider,
    row: dict[str, Any],
    token: UUID,
    prepared: PreparedMotionInput,
    illustrations: MotionIllustrations | None,
) -> tuple[PreparedMotionInput, HTMLMotionComposition]:
    operation = row["operation_id"]
    job = MotionModelRequest(
        operation_id=uuid5(operation, "generate:0"),
        kind="generate",
        context=prepared.context,
        assets=prepared.assets,
        source_frames=prepared.source_frames,
        asset_previews=prepared.asset_previews,
        reference_images=prepared.reference_images,
        baseline_frames=prepared.baseline_frames,
    )
    if staged_generation_enabled(prepared.context):
        plan = await plan_motion(effects, provider, row, token, prepared)
        return await implement_motion(effects, provider, row, token, prepared, plan, illustrations)
    generated = await effects.model(row, token, provider, job)
    if generated.composition is None:
        raise AuthError("MOTION_GENERATION_RESULT_INVALID", 409)
    return prepared, generated.composition


def construction_job(row: dict[str, Any], prepared: PreparedMotionInput) -> MotionModelRequest:
    return MotionModelRequest(
        operation_id=uuid5(row["operation_id"], "generate:0"),
        kind="generate",
        context=prepared.context,
        assets=prepared.assets,
        source_frames=prepared.source_frames,
        asset_previews=prepared.asset_previews,
        reference_images=prepared.reference_images,
        baseline_frames=prepared.baseline_frames,
    )


async def plan_motion(
    effects: MotionEffects,
    provider: MotionModelProvider,
    row: dict[str, Any],
    token: UUID,
    prepared: PreparedMotionInput,
) -> MotionConstructionPlan:
    if not staged_generation_enabled(prepared.context):
        raise AuthError("MOTION_CHECKPOINT_STAGED_REQUIRED", 409)
    from app.services.motion_preflight import run_preflight

    require_quality_readiness(prepared.context)
    run_preflight(effects.requests.settings, prepared.context)
    reserve = effects.requests.settings.motion_ai_reservation_usd_micros
    required = reserve if prepared.context.get("request", {}).get("review_checkpoints") else 3 * reserve
    if prepared.context.get("photo_motion", {}).get("planning_policy") == "photo-production-v1":
        # Admit the complete configured path before paying for its plan; never increase the ceiling.
        required = (3 + 2 * row["max_corrections"]) * reserve
    if not await effects.capacity(row, token, required):
        raise AuthError("MOTION_CONSTRUCTION_BUDGET_REQUIRED", 409)
    job = replace(construction_job(row, prepared), operation_id=uuid5(row["operation_id"], "generate:plan:0"))
    planned = await effects.model(row, token, provider, job)
    plan = planned.construction_plan
    if plan is None or planned.composition is not None:
        raise AuthError("MOTION_PLANNING_RESULT_INVALID", 409)
    # Do not run validate_declarations / motion gates here: that would fail-closed on
    # repairable codes (e.g. SOUND_ACTION) before accept_construction_plan can snap/omit/replan.
    if plan.audio.model_dump(mode="json") != prepared.audio:
        raise AuthError("MOTION_ORIGINAL_AUDIO_CHANGED", 409)
    return plan


async def _record_plan_repair(
    effects: MotionEffects,
    row: dict[str, Any],
    token: UUID,
    index: int,
    receipt: PlanRepairReceipt,
    *,
    status: str,
    event_kind: str,
    namespace: str = "plan-repair",
) -> None:
    # Lab rows reuse run_id as operation_id; namespace must differ per stage so
    # accept and storyboard repairs never collide on plan-repair:1.
    operation = uuid5(row["operation_id"], f"{namespace}:{index}")
    payload = {"purpose": "plan_repair", "status": status, "event_kind": event_kind, **receipt.as_payload()}
    context = row.get("_prepared_context") if isinstance(row.get("_prepared_context"), dict) else {}
    if status == "failed" and learning_enabled(context):
        payload["learning"] = propose_lesson(
            source="plan_repair",
            code=receipt.code,
            evidence={"path": receipt.path, "cause": receipt.cause},
            scope=scope_for_code(receipt.code),
        )
    await effects.claim(row, token, operation, "correct", payload)
    await effects.received(row, token, operation, payload, 0)
    execution = getattr(effects, "execution", None)
    run = getattr(effects, "run", None)
    if execution is None or run is None:
        return
    from app.services.creation_lab_drafts import ZERO
    from app.services.creation_lab_execution import CreationLabExecution

    trace = uuid5(operation, "evidence")
    await execution.evidence(
        row["actor_id"],
        run,
        token,
        trace,
        "plan_repair",
        payload,
        effect=operation,
    )
    async with effects.requests.database.transaction(ZERO, row["actor_id"]) as session:
        await execution.guard(session, row["actor_id"], run, "admin.creation_lab.trace.record")
        await CreationLabExecution.event(session, run, uuid5(operation, event_kind), event_kind, trace)


async def accept_construction_plan(
    effects: MotionEffects,
    provider: MotionModelProvider,
    row: dict[str, Any],
    token: UUID,
    prepared: PreparedMotionInput,
    plan: MotionConstructionPlan,
    *,
    namespace: str = "plan-repair",
    repair_operation: str = "generate:plan:repair:1",
    allow_replan: bool = True,
    prior_receipts: list[PlanRepairReceipt] | None = None,
    local_repairs: int = 0,
) -> MotionConstructionPlan:
    """Validate plan gates; local repair up to 3; one paid AI replan; else fail with receipt."""
    if not repair_enabled(prepared.context):
        return plan
    asset_ids = {asset.id for asset in prepared.assets}
    receipts = prior_receipts if prior_receipts is not None else []
    replanned = False
    current = plan
    # Learning proposals read context without holding row locks during provider IO.
    row = {**row, "_prepared_context": prepared.context}
    while True:
        try:
            validate_declarations(current, prepared)
            require_staging_materials(current, prepared.context)
            validate_construction_gates(
                current, prepared.context, duration_ms=prepared.duration_ms, asset_ids=asset_ids
            )
            return current
        except AuthError as exc:
            code = exc.code
            kind = classify(code)
            if kind == "fail_closed":
                receipt = PlanRepairReceipt(
                    code=code,
                    kind="fail_closed",
                    title="Erro de contrato/config",
                    cause="Gate fail-closed; plano não é mutável com segurança.",
                    fix="Corrigir material/config; sem reparo automático.",
                    path="",
                    before=None,
                    after=None,
                )
                receipts.append(receipt)
                await _record_plan_repair(
                    effects,
                    row,
                    token,
                    len(receipts),
                    receipt,
                    status="failed",
                    event_kind="effect.plan_repair_failed",
                    namespace=namespace,
                )
                raise
            if kind == "local" and local_repairs < MAX_LOCAL_REPAIRS:
                repaired, receipt = repair_construction_plan(current, prepared.context, code, asset_ids=asset_ids)
                if repaired is not None and receipt.kind == "local":
                    current = repaired  # type: ignore[assignment]
                    local_repairs += 1
                    receipts.append(receipt)
                    await _record_plan_repair(
                        effects,
                        row,
                        token,
                        len(receipts),
                        receipt,
                        status="repaired",
                        event_kind="effect.plan_repaired",
                        namespace=namespace,
                    )
                    continue
                receipts.append(receipt)
            else:
                repaired, receipt = repair_construction_plan(current, prepared.context, code, asset_ids=asset_ids)
                receipts.append(receipt)
            if allow_replan and not replanned:
                current = await ai_replan_construction_plan(
                    effects,
                    provider,
                    row,
                    token,
                    prepared,
                    receipts=receipts,
                    triggering_code=code,
                    namespace=namespace,
                    repair_operation=repair_operation,
                )
                replanned = True
                continue
            await _record_plan_repair(
                effects,
                row,
                token,
                len(receipts),
                receipts[-1],
                status="failed",
                event_kind="effect.plan_repair_failed",
                namespace=namespace,
            )
            raise_repair_exhausted(receipts)


async def ai_replan_construction_plan(
    effects: MotionEffects,
    provider: MotionModelProvider,
    row: dict[str, Any],
    token: UUID,
    prepared: PreparedMotionInput,
    *,
    receipts: list[PlanRepairReceipt],
    triggering_code: str,
    namespace: str,
    repair_operation: str,
) -> MotionConstructionPlan:
    """One paid Gauntlet replan with gap feedback; appends receipt or fails closed."""
    reserve = effects.requests.settings.motion_ai_reservation_usd_micros
    if not await effects.capacity(row, token, reserve):
        await _record_plan_repair(
            effects,
            row,
            token,
            len(receipts),
            receipts[-1],
            status="failed",
            event_kind="effect.plan_repair_failed",
            namespace=namespace,
        )
        raise_repair_exhausted(receipts)
    feedback = replan_feedback(receipts)
    planning = replace(prepared, context={**prepared.context, "plan_repair_feedback": feedback})
    job = replace(
        construction_job(row, planning),
        operation_id=uuid5(row["operation_id"], repair_operation),
    )
    planned = await effects.model(row, token, provider, job)
    if planned.construction_plan is None or planned.composition is not None:
        await _record_plan_repair(
            effects,
            row,
            token,
            len(receipts),
            receipts[-1],
            status="failed",
            event_kind="effect.plan_repair_failed",
            namespace=namespace,
        )
        raise AuthError("MOTION_PLANNING_RESULT_INVALID", 409) from None
    # Both callers feed this candidate back through the bounded acceptance loop.
    current = planned.construction_plan
    if current.audio.model_dump(mode="json") != prepared.audio:
        raise AuthError("MOTION_ORIGINAL_AUDIO_CHANGED", 409) from None
    ai_receipt = PlanRepairReceipt(
        code=triggering_code,
        kind="ai_replan",
        title="Replano de construção",
        cause=feedback,
        fix="Novo plano via provider com diagnóstico.",
        path="construction_plan",
        before="rejected",
        after="replanned",
    )
    receipts.append(ai_receipt)
    await _record_plan_repair(
        effects,
        row,
        token,
        len(receipts),
        ai_receipt,
        status="replanned",
        event_kind="effect.plan_replanned",
        namespace=namespace,
    )
    return current


async def generate_implementation(
    effects: MotionEffects,
    provider: MotionModelProvider,
    row: dict[str, Any],
    token: UUID,
    prepared: PreparedMotionInput,
    plan: MotionConstructionPlan,
    illustrations: MotionIllustrations | None,
    *,
    calls: int | None = None,
    implementation_operation: UUID | None = None,
) -> tuple[PreparedMotionInput, HTMLMotionComposition]:
    """Paid implement of an already-accepted construction plan (no gate loop).

    Default admit is 1 generate — plan is paid in `plan_motion`. Photo policy keeps a
    larger path. Gauntlet redo after AI replan also passes `calls=1`.
    """
    validate_declarations(plan, prepared)
    validate_planned_type(plan, prepared.context)
    if plan.audio.model_dump(mode="json") != prepared.audio:
        raise AuthError("MOTION_ORIGINAL_AUDIO_CHANGED", 409)
    require_staging_materials(plan, prepared.context)
    prepared = apply_planned_sound(prepared, plan)
    reserve = effects.requests.settings.motion_ai_reservation_usd_micros
    image_reserve = (prepared.context.get("illustration_generation") or {}).get("reservation_usd_micros", 0)
    if calls is None:
        calls = 1
        if prepared.context.get("photo_motion", {}).get("planning_policy") == "photo-production-v1":
            calls = 2 + 2 * row["max_corrections"]
    if type(calls) is not int or calls < 1:
        raise AuthError("MOTION_CONSTRUCTION_BUDGET_REQUIRED", 409)
    if not await effects.capacity(row, token, calls * reserve + len(plan.illustrations) * image_reserve):
        raise AuthError("MOTION_CONSTRUCTION_BUDGET_REQUIRED", 409)
    if asset_informed_enabled(prepared.context):
        if illustrations is None:
            raise AuthError("MOTION_IMPLEMENTATION_MATERIAL_RESOLVER_REQUIRED", 409)
        prepared = await illustrations.prepare(row, token, prepared, plan)
        prepared = prepare_implementation_materials(plan, prepared)
    return await implement_prepared_plan(effects, provider, row, token, prepared, plan, implementation_operation)


async def implement_prepared_plan(
    effects: MotionEffects,
    provider: MotionModelProvider,
    row: dict[str, Any],
    token: UUID,
    prepared: PreparedMotionInput,
    plan: MotionConstructionPlan,
    implementation_operation: UUID | None = None,
    *,
    base_composition: HTMLMotionComposition | None = None,
) -> tuple[PreparedMotionInput, HTMLMotionComposition]:
    """Reuse verified material bytes when only the executed design needs revision."""
    import asyncio

    from app.services.motion_composition_cards import composition_cards

    validate_planned_type(plan, prepared.context)
    cards = await asyncio.to_thread(composition_cards, plan, prepared)
    job = replace(construction_job(row, prepared), construction_plan=plan, composition_cards=tuple(cards),
                  composition=base_composition)
    if implementation_operation is not None:
        job = replace(job, operation_id=implementation_operation)
    if base_composition is not None:
        from app.schemas.motion_production import MotionReview
        from app.services.motion_corrections import correction_enabled, correction_scope

        review = MotionReview.model_validate(prepared.context["direction_feedback"]["review"])
        ctx = dict(prepared.context)
        if correction_enabled(ctx):
            ctx["correction_scope"] = correction_scope(base_composition, review)
        job = replace(job, kind="correct", review=review, context=ctx, single_response=True)
    generated = await effects.model(row, token, provider, job)
    if generated.composition is None:
        raise AuthError("MOTION_GENERATION_RESULT_INVALID", 409)
    expected = plan.model_dump(mode="json")
    actual = generated.composition.model_dump(mode="json", exclude={"html", "scene_init"})
    actual.setdefault("illustrations", [])
    if actual != expected:
        raise AuthError("MOTION_CONSTRUCTION_PLAN_CHANGED", 409)
    return prepared, generated.composition


async def implement_motion(
    effects: MotionEffects,
    provider: MotionModelProvider,
    row: dict[str, Any],
    token: UUID,
    prepared: PreparedMotionInput,
    plan: MotionConstructionPlan,
    illustrations: MotionIllustrations | None,
) -> tuple[PreparedMotionInput, HTMLMotionComposition]:
    plan = await accept_construction_plan(effects, provider, row, token, prepared, plan)
    from app.adapters.motion_ai import MotionAIError

    try:
        return await generate_implementation(effects, provider, row, token, prepared, plan, illustrations)
    except MotionAIError as exc:
        if (
            exc.code != "MOTION_PLAN_REVISION_REQUIRED"
            or not exc.revision_reason
            or not repair_enabled(prepared.context)
            or prepared.context.get("request", {}).get("review_checkpoints")
            or plan.illustrations  # Already purchased against this run and asset identity.
            or not row.get("max_corrections")
        ):
            raise
        reason = exc.revision_reason
    # Use a fresh durable identity for the revision; never resubmit the failed effect.
    revision = {**row, "operation_id": uuid5(row["operation_id"], "implementation-plan-revision:1")}
    planning = replace(
        prepared,
        context={
            **prepared.context,
            "plan_repair_feedback": reason,
            "previous_construction_plan": plan.model_dump(mode="json"),
        },
    )
    revised = await plan_motion(effects, provider, revision, token, planning)
    revised = await accept_construction_plan(effects, provider, revision, token, prepared, revised)
    return await generate_implementation(
        effects,
        provider,
        row,
        token,
        prepared,
        revised,
        illustrations,
        implementation_operation=uuid5(revision["operation_id"], "generate:0"),
    )
