"""Visual gate on actual browser rasters before asking for owner approval."""

from typing import Any
from uuid import UUID, uuid5

from app.adapters.motion_html_renderer import RenderedMotion
from app.adapters.motion_inputs import PreparedMotionInput
from app.schemas.motion_production import HTMLMotionComposition, MotionReview
from app.services.auth import AuthError
from app.services.motion_editorial import editorial_review_context
from app.services.motion_effects import MotionEffects
from app.services.motion_protocols import MotionModelProvider, MotionModelRequest
from app.services.motion_review import decode_review, validate_review


async def review_storyboard(
    row: dict[str, Any],
    token: UUID,
    prepared: PreparedMotionInput,
    composition: HTMLMotionComposition,
    rendered: RenderedMotion,
    effects: MotionEffects,
    provider: MotionModelProvider,
    operation: UUID,
    *,
    recapture_evidence: dict[str, Any] | None = None,
    saved_review: MotionReview | None = None,
    saved_review_text: str | None = None,
) -> dict[str, Any] | None:
    context = {
        **prepared.context,
        **editorial_review_context(composition, prepared.context, {a.id for a in prepared.assets}),
        "review_stage": "storyboard",
        "stage_scope": "O parecer deste estágio avalia se os quadros podem seguir à decisão humana. "
        "Julgue o critério técnico pela integridade e dimensões dos PNGs recebidos. "
        "Registre como limitações a codificação final, a escuta e o determinismo entre execuções, "
        "que dependem de evidências posteriores. Aponte qualquer insuficiência visual real.",
        "render_diagnostics": {"evidence_source": "browser_keyframes", "audio_observed": False},
    }
    if recapture_evidence is not None:
        context["recapture_evidence"] = recapture_evidence
    context["stage_scope"] += (
        " O marcador seek_determinism incerto por ausência de teste reverso é diferível no storyboard, "
        "como o áudio e a codificação. Considere a recaptura quando fornecida: o hash de cada PNG vincula "
        "as duas execuções independentes em ordem cronológica. Ela não mede seek reverso. "
        "Se todos os requisitos visuais desta etapa passam, adequate libera a decisão sobre os quadros; "
        "declare as verificações posteriores nas limitations. Insuficiência de evidência visual continua bloqueando."
    )
    if sync := context.get("design_system_contract"):
        if sync.get("storyboard_visual_gate"):
            context["cut_evidence_required"] = [
                {"cut_ms": scene.start_ms, "current_frames_ms": [
                    f.ms for f in rendered.evidence if abs(f.ms - scene.start_ms) <= 200
                ]} for scene in composition.motion_plan.scenes[1:]
            ]
            context["stage_scope"] += (
                " Examine os dois lados de cada cut_evidence_required e cite pelo menos um frame de cada lado "
                "dentro de 200 ms em design_checks ou no temporal_check continuity. Avalie a passagem real."
            )
    if measurement := context.pop("measured_cta", None):
        from app.services.motion_reading_evidence import verify_reading_evidence

        context["closing_text_measurement"] = verify_reading_evidence(measurement, rendered.evidence)
    if (prepared.context.get("creative_brief") or {}).get("motion_reference") or prepared.context.get(
        "direction_reference"
    ):
        context["composition_review"] = {
            "cards_ms": [scene.keyframe_ms for scene in composition.motion_plan.scenes],
            "cuts_ms": [scene.start_ms for scene in composition.motion_plan.scenes[1:]],
            "instruction": "Julgue o card em tamanho final: foco, hierarquia, contraste e texto sobre a mídia. "
            "Compare os quadros vizinhos do corte: onde o olhar sai e pousa? Avalie o mecanismo da referência. "
            "Verifique se o texto permanece legível sobre a fonte em movimento, se uma forma corta ou cobre a frase, "
            "e se há mudança observável entre entrada, gesto e repouso. Avalie cada página do carrossel sozinha. "
            "Se a colagem disputa atenção, descreva o foco a preservar no novo card e o intervalo da mudança. "
            "Indique os problemas mais importantes com tempo e evidência. Reserve escuta e ritmo contínuo para o MP4.",
        }
    if prepared.context.get("visual_progression_contract", {}).get("version") == "motion-progression-v3":
        context["attention_review"] = {
            "instruction": "Avalie cada foco comparando quadros da cena e da fonte no intervalo declarado. "
            "Aponte a cena e os tempos se o foco não for visível. Registre incerteza se faltarem amostras.",
            "scenes": [
                {
                    "scene": scene.id,
                    "driver": record.concept.attention_driver or "graphic",
                    "timeline_ms": [scene.start_ms, scene.end_ms],
                    "source_ms": [record.source.in_ms, record.source.out_ms],
                }
                for scene in (composition.motion_plan.scenes if composition.motion_plan else ())
                if (record := scene.scene_record)
            ],
        }
    request = MotionModelRequest(
        operation_id=uuid5(operation, "visual-review"),
        kind="review",
        single_response=True,  # The visual gate consumes one complete, structured verdict.
        context=context,
        assets=prepared.assets,
        frames=rendered.evidence,
        composition=composition,
        source_frames=prepared.source_frames,
        asset_previews=prepared.asset_previews,
        reference_images=prepared.reference_images,
        baseline_frames=prepared.baseline_frames,
    )
    review = decode_review(request, saved_review_text) if saved_review_text is not None else saved_review
    if review is None:
        review = (await effects.model(row, token, provider, request)).review
    if review is None:
        raise AuthError("MOTION_STORYBOARD_REVIEW_MISSING", 409)
    validate_review(request, review)
    if review.verdict == "adequate":
        return None
    actionable = [i for i in review.issues if i.actionable and i.severity in {"major", "blocking"}]
    if review.verdict == "reject" and prepared.context.get("direction_loop_contract"):
        from app.services.motion_direction_loop import priority_gap

        direction = priority_gap(review)
        if direction:
            return {"review": review.model_dump(mode="json"), "primary_gap": direction}
    if not actionable:
        # An uncertain frame review is not a quality approval, nor grounds for a
        # speculative paid correction. The gate exposes the missing evidence.
        raise AuthError("MOTION_STORYBOARD_REVIEW_INSUFFICIENT", 409)
    gap = sorted(actionable, key=lambda i: (i.severity != "blocking", i.at_ms))[0]
    return {"review": review.model_dump(mode="json"), "primary_gap": gap.model_dump(mode="json")}
