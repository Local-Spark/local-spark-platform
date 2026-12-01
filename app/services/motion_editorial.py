"""D5/D6 pre-render verification. Warnings are not a creative approval."""

from typing import Any

from app.schemas.motion_production import HTMLMotionComposition, MotionConstructionPlan
from app.services.auth import AuthError
from app.services.motion_person_mask import person_mask_ready

PACING_TARGET_MS = {"slow-balanced": (2000, 4000), "balanced": (1500, 4000), "rapid-fire": (1000, 2500)}
PACING_TOLERANCE_MS = 500


def pacing_in_range(pacing: str, duration_ms: int, scenes: int) -> bool:
    low, high = PACING_TARGET_MS[pacing]
    return (low - PACING_TOLERANCE_MS) * scenes <= duration_ms <= (high + PACING_TOLERANCE_MS) * scenes


EDITORIAL_CONTRACT = {
    "version": "motion-editorial-process-v1",
    "rules": (
        "motion_plan.edit_plan lista um beat por cena, com scene_id, t0_ms/t1_ms contíguos, edit_style, "
        "format M01/M03/M04 (e M02 só se person_mask ready), hook_role plant/develop/rehook/close. "
        "Primeiro opening/plant, rehook começa entre 40–60%, close no terço final. Pacing orienta "
        "duração média, com margem de 0,5s para sinalizar revisão. A média é indicativa. Cada cena inclui scene_record: scene_id, revision=1, source "
        "(in/out da EDL, phrase real contida no texto da transcrição — junção dos cues word-level — "
        "ou vazia sem ASR, anchors existentes com confidence estimated e text+start_ms de um cue), "
        "concept (ganho, formato, operação, entry/exit, protected_region em frações de tela, states "
        "com deltas, text exato e hold_s), assets autorizados, checks not_checked (audio pode "
        "not_applicable sem áudio). Não invente checks pass nem âncoras verified. M05 indisponível. "
        "M02 = cover + plate full-bleed atrás + matte assets/person-matte.png + região protegida. "
        "M03 requer região protegida; M04 = pip; M01 = cover. Preferir 3 styles em cada 4 beats, "
        "sem rotação cega. Plano verificado não é aprovação criativa. Texto tem repouso ≥0,4s/palavra."
    ),
}


def transcript_cues(transcript: dict[str, Any] | None) -> list[dict[str, Any]]:
    """Normalize cue dicts from sealed transcript / speech_result dumps."""
    cues: list[dict[str, Any]] = []
    for cue in (transcript or {}).get("cues", []) or []:
        if isinstance(cue, dict):
            cues.append(cue)
            continue
        text = getattr(cue, "text", None)
        start = getattr(cue, "start_ms", None)
        if text is not None and start is not None:
            cues.append({"text": text, "start_ms": start})
    return cues


def transcript_supports_phrase(phrase: str, transcript: dict[str, Any] | None) -> bool:
    """Phrase may span many word cues; match full transcript text, not a single cue."""
    if not phrase:
        return True
    cues = transcript_cues(transcript)
    if any(phrase in (cue.get("text") or "") for cue in cues):
        return True
    haystack = (transcript or {}).get("text") or " ".join(cue.get("text") or "" for cue in cues)
    return phrase in haystack


def anchor_matches_cue(anchor: Any, cues: list[dict[str, Any]]) -> bool:
    return any(cue.get("text") == anchor.text and cue.get("start_ms") == anchor.t_ms for cue in cues)


def verify_editorial(
    artifact: HTMLMotionComposition | MotionConstructionPlan, context: dict[str, Any], asset_ids: set[str]
) -> tuple[str, ...]:
    contract = context.get("editorial_process_contract")
    if contract is None:
        return ()
    if contract.get("version") != EDITORIAL_CONTRACT["version"]:
        raise AuthError("MOTION_EDIT_PLAN_INVALID", 409)
    plan = artifact.motion_plan
    if plan is None or not plan.edit_plan or len(plan.edit_plan) != len(plan.scenes):
        raise AuthError("MOTION_EDIT_PLAN_INVALID", 409)
    beats = plan.edit_plan
    if beats[0].edit_style != "opening" or beats[0].hook_role != "plant" or beats[-1].hook_role != "close":
        raise AuthError("MOTION_EDIT_PLAN_INVALID", 409)
    if not any(b.hook_role == "rehook" and 0.4 <= b.t0_ms / plan.duration_ms <= 0.6 for b in beats):
        raise AuthError("MOTION_RETENTION_SPINE_INVALID", 409)
    if beats[-1].t0_ms < plan.duration_ms * 2 / 3:
        raise AuthError("MOTION_RETENTION_SPINE_INVALID", 409)
    pacing = context["creative_brief"]["envelope"]["pacing"]
    warnings = []
    if not pacing_in_range(pacing, plan.duration_ms, len(beats)):
        warnings.append("MOTION_EDIT_PACING_OUTSIDE_GUIDE")
    end = 0
    transcript = context.get("transcript") or {}
    cues = transcript_cues(transcript if isinstance(transcript, dict) else {})
    formats = {"M01", "M03", "M04"} | ({"M02"} if person_mask_ready(context) else set())
    for beat, scene in zip(beats, plan.scenes, strict=True):
        layout, record = scene.video_layout, scene.scene_record
        if (
            beat.scene_id != scene.id
            or beat.t0_ms != end
            or beat.t1_ms <= beat.t0_ms
            or (beat.t0_ms, beat.t1_ms) != (scene.start_ms, scene.end_ms)
            or beat.format not in formats
        ):
            raise AuthError("MOTION_EDIT_PLAN_INVALID", 409)
        end = beat.t1_ms
        expected_mode = "pip" if beat.format == "M04" else "cover"
        if layout is None or layout.edit is None or layout.mode != expected_mode:
            raise AuthError("MOTION_EDIT_FORMAT_INVALID", 409)
        if (
            record is None
            or record.scene_id != scene.id
            or record.concept.format != beat.format
            or (record.source.in_ms, record.source.out_ms) != (layout.edit.source_in_ms, layout.edit.source_out_ms)
        ):
            raise AuthError("MOTION_SCENE_RECORD_INVALID", 409)
        region = record.concept.protected_region
        if beat.format in {"M02", "M03"} and (
            region is None or region.x + region.width > 1 or region.y + region.height > 1
        ):
            raise AuthError("MOTION_SCENE_PROTECTED_REGION_REQUIRED", 409)
        used = {e.asset_id for e in scene.elements if e.asset_id is not None}
        recorded = [a.id for a in record.assets]
        if len(recorded) != len(set(recorded)) or not used <= set(recorded) <= asset_ids:
            raise AuthError("MOTION_SCENE_ASSET_INVALID", 409)
        if any(value not in {"not_checked", "not_applicable"} for value in record.checks.model_dump().values()):
            raise AuthError("MOTION_SCENE_CHECKS_UNVERIFIED", 409)
        if any(
            a.confidence != "estimated" or not anchor_matches_cue(a, cues) for a in record.source.anchors
        ) or not transcript_supports_phrase(record.source.phrase, transcript if isinstance(transcript, dict) else {}):
            raise AuthError("MOTION_SCENE_ANCHOR_UNVERIFIED", 409)
        if any(t.hold_s < 0.4 * len(t.string.split()) for t in record.concept.text):
            raise AuthError("MOTION_SCENE_READING_HOLD_INVALID", 409)
        # Evidence style requires real kit plate — never stock as customer proof.
        if beat.edit_style == "evidence":
            plates = {
                a.id
                for a in record.assets
                if a.role == "plate" and a.kind in {"video", "image"} and not a.id.startswith("assets/stock")
            }
            if not plates or not (plates & used):
                raise AuthError("MOTION_EVIDENCE_REAL_REQUIRED", 409)
            if any(a.role == "stock_complement" for a in record.assets):
                raise AuthError("MOTION_EVIDENCE_REAL_REQUIRED", 409)
    if end != plan.duration_ms:
        raise AuthError("MOTION_EDIT_PLAN_INVALID", 409)
    if any(len({b.edit_style for b in beats[i : i + 4]}) < 3 for i in range(len(beats) - 3)):
        warnings.append("MOTION_EDIT_VARIETY_LOW")
    return tuple(warnings)


def editorial_review_context(
    artifact: HTMLMotionComposition, context: dict[str, Any], asset_ids: set[str]
) -> dict[str, Any]:
    if not context.get("editorial_process_contract"):
        return {}
    warnings = verify_editorial(artifact, context, asset_ids)
    plan = artifact.motion_plan
    assert plan and plan.edit_plan
    pacing = context["creative_brief"]["envelope"]["pacing"]
    review: dict[str, Any] = {
        "editorial_warnings": list(warnings),
        "pacing_review": {
            "profile": pacing,
            "target_mean_ms": PACING_TARGET_MS[pacing],
            "mean_ms": round(plan.duration_ms / len(plan.edit_plan)),
            "scenes": [{"id": s.id, "start_ms": s.start_ms, "end_ms": s.end_ms} for s in plan.scenes],
            "instruction": "Compare abertura, evolução da ação e tempo de leitura do convite com o pedido. "
            "A média apenas orienta a inspeção. Só proponha correção de ritmo com cena, intervalo, "
            "efeito observado e evidência temporal. No storyboard, reserve julgamento sobre cadência "
            "contínua para a revisão após render. Se a amostra for insuficiente, registre o limite "
            "da observação. O desvio numérico sozinho nunca justifica reprovação ou replanejamento.",
        },
    }
    if artifact.scene_direction:
        directions = {scene.scene_id: scene for scene in artifact.scene_direction.scenes}
        review["scene_intent_review"] = {
            "scenes": [
                {
                    "id": scene.id,
                    "start_ms": scene.start_ms,
                    "end_ms": scene.end_ms,
                    "message": scene.message,
                    "brief_basis": directions[scene.id].brief_basis,
                    "representation": directions[scene.id].visual_representation,
                    "action": directions[scene.id].narrative_action,
                    "attention_order": list(directions[scene.id].attention_order),
                }
                for scene in plan.scenes
                if scene.id in directions
            ],
            "instruction": (
                "Leia o pedido original e as decisões explícitas de direção desta peça. Para cada cena, "
                "julgue nos quadros se o público consegue entender sua mensagem pela representação escolhida. "
                "Uma representação alternativa pode ser uma sugestão criativa. Para reprovar, identifique "
                "a exigência explícita descumprida ou um problema perceptível, com cena, tempo e evidência. "
                "Se o próprio plano contrariar o briefing, explique o conflito. Se a execução criar associação "
                "enganosa, perder legibilidade ou desviar o foco, registre o efeito observado. "
                "O plano declara a intenção; a evidência visual sustenta o parecer."
            ),
        }
    if insert := context.get("approved_visual_insert"):
        review["approved_insert_review"] = {
            "start_ms": round(insert["start_frame"] * 1000 / 30),
            "end_ms": round(insert["end_frame"] * 1000 / 30),
            "direction": insert["direction"],
            "instruction": "Neste intervalo a direção aprovada substitui a representação anterior. "
            "Examine a entrada e a saída separadamente. Compare o último foco visível antes de cada corte "
            "com o primeiro depois dele. Cite o que liga os dois, ou onde o olhar se perde. Ao reunir foto e "
            "vídeo, confira se a ação de cada camada serve à direção da cena. Considere um corte seco ou uma "
            "foto parada quando fizerem sentido. Avalie legibilidade e indique os instantes observados.",
        }
    return review
