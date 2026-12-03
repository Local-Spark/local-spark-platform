"""Deterministic plan repairs before implement; AI replan only when local repair is unsafe."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any, Literal

from app.schemas.motion_audiovisual import MotionAudiovisualDesign, MotionPlannedSound, MotionSoundOmission
from app.schemas.motion_editorial import SceneState
from app.schemas.motion_production import HTMLMotionComposition, MotionConstructionPlan
from app.services.auth import AuthError
from app.services.motion_editorial_sound import perceptible_handoff

PlanLike = HTMLMotionComposition | MotionConstructionPlan
PlanRepairKind = Literal["local", "ai_replan", "fail_closed"]

MAX_LOCAL_REPAIRS = 3
SFX_SNAP_WINDOW_MS = 1500
SFX_ACTION_TOLERANCE_MS = 100
EDL_CROP_DELTA = 0.04

PLAN_REPAIR_CONTRACT = {
    "version": "motion-plan-repair-v1",
    "max_local_repairs": MAX_LOCAL_REPAIRS,
    "max_ai_replans": 1,
    "rules": "Gates de plano que param a peça: reparo local determinístico até 3 vezes; "
    "senão um replano pago com o diagnóstico; fail-closed só para contrato/budget/config. "
    "Receipt auditável (effect.plan_repaired / effect.plan_replanned / effect.plan_repair_failed). "
    "Não inventar material nem afrouxar pin de brief.",
}


def repair_enabled(context: dict[str, Any]) -> bool:
    contract = context.get("plan_repair_contract")
    return bool(contract and contract.get("version") == PLAN_REPAIR_CONTRACT["version"])


# Codes that stop a piece at plan/accept and how we treat them.
LOCAL_CODES = frozenset(
    {
        "MOTION_VIDEO_INTENTIONAL_MOTION_REQUIRED",
        "MOTION_EDITORIAL_SOUND_ACTION_REQUIRED",
        "MOTION_EDITORIAL_SOUND_PIN_REQUIRED",
        "MOTION_EDITORIAL_EDL_COSMETIC",
        "MOTION_VIDEO_EDL_COSMETIC",
        "MOTION_VIDEO_CROP_UNSAFE",
        "MOTION_VIDEO_SOUND_LICENSE_REQUIRED",
        "MOTION_VIDEO_AUDIO_TRACK_LIMIT",
        "MOTION_SOUND_ACTION_INVALID",
        "MOTION_VIDEO_CTA_WINDOW_INVALID",
        "MOTION_VIDEO_HANDOFF_COVER_REQUIRED",
        "MOTION_VIDEO_VIEWPORT_INVALID",
        "MOTION_VIDEO_BACKGROUND_REQUIRED",
        "MOTION_SCENE_READING_HOLD_INVALID",
        "MOTION_SCENE_ANCHOR_UNVERIFIED",
        "MOTION_VIDEO_STATE_PROGRESSION_REQUIRED",
        "MOTION_QCR_READING_HOLD",
        "MOTION_QCR_NUMBER_HOLD",
        "MOTION_PLAN_DURATION_CHANGED",
        "MOTION_PLAN_STYLE_UNAVAILABLE",
        "MOTION_PLAN_ASSET_UNAVAILABLE",
        "MOTION_STOCK_IDENTITY_FORBIDDEN",
        "MOTION_STOCK_PROVENANCE_REQUIRED",
        "MOTION_SPEECH_BEAT_INVALID",
        "MOTION_PHOTO_CTA_WINDOW_INVALID",
        "MOTION_PHOTO_FULL_BLEED_REQUIRED",
        "MOTION_PHOTO_HOLD_TOO_LONG",
        "MOTION_PHOTO_DECORATION_FORBIDDEN",
    }
)

FAIL_CLOSED_CODES = frozenset(
    {
        "MOTION_EDITORIAL_SOUND_INVALID",
        "MOTION_CONSTRUCTION_BUDGET_REQUIRED",
        "MOTION_CHECKPOINT_STAGED_REQUIRED",
        "MOTION_ORIGINAL_AUDIO_CHANGED",
        "MOTION_CONSTRUCTION_PLAN_CHANGED",
        "MOTION_CREATIVE_BRIEF_DRIFT",
        "MOTION_CREATIVE_BRIEF_INVALID",
        "MOTION_CREATIVE_BRIEF_KIT_UNSUPPORTED",
        "MOTION_CREATIVE_RUNTIME_CHANGED",
        "MOTION_VIDEO_CONTRACT_CHANGED",
        "MOTION_VIDEO_GUARD_CHANGED",
        "MOTION_SOUND_LIBRARY_CHANGED",
        "MOTION_SOUND_LIBRARY_UNAVAILABLE",
        "MOTION_SOUND_FILE_CHANGED",
        "MOTION_IMPLEMENTATION_MATERIAL_RESOLVER_REQUIRED",
        "MOTION_GENERATION_CONTRACT_REQUIRED",
        "MOTION_GENERATION_CONTRACT_UNKNOWN",
        "MOTION_CREATIVE_CONTRACT_UNKNOWN",
    }
)


@dataclass(frozen=True)
class PlanRepairReceipt:
    code: str
    kind: PlanRepairKind
    title: str
    cause: str
    fix: str
    path: str
    before: Any
    after: Any

    def as_payload(self) -> dict[str, Any]:
        return asdict(self)


def classify(code: str) -> PlanRepairKind:
    if code in FAIL_CLOSED_CODES:
        return "fail_closed"
    if code in LOCAL_CODES:
        return "local"
    return "ai_replan"


# Gauntlet gap #1 hints: teach the builder what to fix, do not mutate style in-validator.
REPLAN_GAP_HINTS: dict[str, str] = {
    "MOTION_VIDEO_KINETIC_TEXT_REQUIRED": (
        "Gap #1 cinética: cada text_element_id com beats[0]=enter em scene.start_ms e "
        "beats[-1]=exit em scene.end_ms; sem hold opacity 0 nas pontas. Stagger atrasa o "
        "settle dentro do enter — nunca hold fantasma antes do enter."
    ),
}


def replan_feedback(receipts: list[PlanRepairReceipt]) -> str:
    lines = []
    for item in sorted(receipts, key=lambda r: r.code != "MOTION_VIDEO_INTENTIONAL_MOTION_REQUIRED"):
        lines.append(f"{item.code}: {item.cause} → {item.fix}")
    body = " | ".join(lines)
    hint = ""
    for item in reversed(receipts):
        hint = REPLAN_GAP_HINTS.get(item.code, "")
        if hint:
            break
    if hint:
        body = f"{hint} | {body}" if body else hint
    return body[:2000]


def _action_beats(plan: PlanLike) -> list[tuple[str, str, int]]:
    if plan.motion_plan is None:
        return []
    beats: list[tuple[str, str, int]] = []
    for scene in plan.motion_plan.scenes:
        for element in scene.elements:
            if element.role == "text":
                continue
            for beat in element.beats:
                if beat.phase in {"enter", "transform"}:
                    beats.append((scene.id, element.id, beat.start_ms))
    return beats


def _omit_sound(design: MotionAudiovisualDesign, sound: MotionPlannedSound, reason: str) -> MotionAudiovisualDesign:
    omitted = list(design.omitted_sounds) + [MotionSoundOmission(candidate_id=sound.candidate_id, reason=reason)]
    kept = tuple(item for item in design.sounds if item is not sound)
    return design.model_copy(update={"sounds": kept, "omitted_sounds": tuple(omitted[:8])})


def _beat_end_ms(plan: PlanLike, scene_id: str, element_id: str, start_ms: int) -> int | None:
    if plan.motion_plan is None:
        return None
    for scene in plan.motion_plan.scenes:
        if scene.id != scene_id:
            continue
        for element in scene.elements:
            if element.id != element_id:
                continue
            for beat in element.beats:
                if beat.start_ms == start_ms and beat.phase in {"enter", "transform"}:
                    return beat.end_ms
    return None


def _sound_window_valid(plan: PlanLike, context: dict[str, Any], sound: MotionPlannedSound) -> bool:
    """Mirror motion_sound_library beat-cover rule (no catalog/trim); used after snap."""
    from app.services.motion_quality import QUALITY_CONTRACT

    if plan.motion_plan is None:
        return False
    scene = next((s for s in plan.motion_plan.scenes if s.id == sound.scene_id), None)
    element = next((e for e in scene.elements if e.id == sound.element_id), None) if scene else None
    if scene is None or element is None:
        return False
    if not scene.start_ms <= sound.action_start_ms < sound.action_end_ms <= scene.end_ms:
        return False
    if sound.offset_ms >= sound.action_end_ms:
        return False
    source = context.get("source", {})
    source_content_action = (
        context.get("quality_contract") == QUALITY_CONTRACT
        and element.role == "video"
        and element.asset_id == source.get("asset_id")
        and sound.action_end_ms <= source.get("duration_ms", 0)
    )
    return any(
        (beat.phase != "hold" or source_content_action)
        and beat.start_ms <= sound.action_start_ms
        and sound.action_end_ms <= beat.end_ms
        for beat in element.beats
    )


def _repair_sound_action(
    plan: PlanLike, context: dict[str, Any], *, code: str = "MOTION_EDITORIAL_SOUND_ACTION_REQUIRED"
) -> tuple[PlanLike | None, PlanRepairReceipt]:
    design = plan.audiovisual
    if design is None or not design.sounds:
        return None, PlanRepairReceipt(
            code=code,
            kind="ai_replan",
            title="SFX fora da ação",
            cause="Há SFX sem beat enter/transform elegível.",
            fix="Replano: declarar acento na ação ou omitir o som.",
            path="audiovisual.sounds",
            before=None,
            after=None,
        )
    catalog = {i["id"]: i for i in context.get("sound_library", {}).get("items", [])}
    beats = _action_beats(plan)
    sounds = list(design.sounds)
    changed = False
    path = "audiovisual.sounds"
    before: Any = None
    after: Any = None
    fix = ""
    for index, sound in enumerate(list(sounds)):
        if sound.candidate_id not in catalog or catalog[sound.candidate_id].get("license") != "CC0-1.0":
            continue
        editorial_ok = any(abs(start - sound.offset_ms) <= SFX_ACTION_TOLERANCE_MS for _, _, start in beats)
        window_ok = _sound_window_valid(plan, context, sound)
        if editorial_ok and window_ok:
            continue
        nearest = min(beats, key=lambda item: abs(item[2] - sound.offset_ms), default=None)
        if nearest is not None and abs(nearest[2] - sound.offset_ms) <= SFX_SNAP_WINDOW_MS:
            scene_id, element_id, start_ms = nearest
            beat_end = _beat_end_ms(plan, scene_id, element_id, start_ms)
            if beat_end is None:
                beat_end = start_ms + 80
            # Clip action to the snapped enter/transform beat so library cover passes.
            action_end = min(max(sound.action_end_ms, start_ms + 80), beat_end)
            if action_end - start_ms < 80:
                # Window too short after clip → omit rather than engessar a peça com SFX cosmético.
                design = _omit_sound(
                    design.model_copy(update={"sounds": tuple(sounds)}),
                    sound,
                    f"Janela de ação não cabe no beat {element_id} ({start_ms}–{beat_end}).",
                )
                sounds = list(design.sounds)
                before = sound.candidate_id
                after = "omitted"
                path = "audiovisual.omitted_sounds"
                fix = f"Omitiu {sound.candidate_id}: ação não cabe no beat de snap."
                changed = True
                break
            before = {
                "offset_ms": sound.offset_ms,
                "action_start_ms": sound.action_start_ms,
                "action_end_ms": sound.action_end_ms,
                "element_id": sound.element_id,
            }
            after = {
                "offset_ms": start_ms,
                "action_start_ms": start_ms,
                "action_end_ms": action_end,
                "element_id": element_id,
            }
            path = f"audiovisual.sounds[{index}]"
            sounds[index] = sound.model_copy(
                update={
                    "offset_ms": start_ms,
                    "action_start_ms": start_ms,
                    "action_end_ms": action_end,
                    "scene_id": scene_id,
                    "element_id": element_id,
                }
            )
            fix = f"Snap SFX → beat {element_id} @{start_ms}ms; action_end {sound.action_end_ms}→{action_end}."
            changed = True
            break
        design = _omit_sound(
            design.model_copy(update={"sounds": tuple(sounds)}),
            sound,
            f"Sem beat enter/transform em ≤{SFX_SNAP_WINDOW_MS}ms de offset {sound.offset_ms}.",
        )
        sounds = list(design.sounds)
        before = sound.candidate_id
        after = "omitted"
        path = "audiovisual.omitted_sounds"
        fix = f"Omitiu {sound.candidate_id}: sem ação próxima."
        changed = True
        break
    if not changed:
        return None, PlanRepairReceipt(
            code=code,
            kind="ai_replan",
            title="SFX fora da ação",
            cause="Nenhum SFX desalinhado reparável localmente.",
            fix="Replano com SFX na ação ou sem SFX.",
            path="audiovisual.sounds",
            before=None,
            after=None,
        )
    design = design.model_copy(update={"sounds": tuple(sounds)}) if design.sounds != tuple(sounds) else design
    if plan.audiovisual is not None and design.sounds != plan.audiovisual.sounds:
        design = design.model_copy(update={"sounds": tuple(sounds)})
    repaired = plan.model_copy(update={"audiovisual": design})
    return repaired, PlanRepairReceipt(
        code=code,
        kind="local",
        title="SFX alinhado à ação",
        cause="SFX fora do beat de ação (offset e/ou janela action_start/end).",
        fix=fix,
        path=path,
        before=before,
        after=after,
    )


def _repair_sound_pin(plan: PlanLike, context: dict[str, Any]) -> tuple[PlanLike | None, PlanRepairReceipt]:
    design = plan.audiovisual
    if design is None:
        return None, PlanRepairReceipt(
            code="MOTION_EDITORIAL_SOUND_PIN_REQUIRED",
            kind="ai_replan",
            title="SFX sem pin",
            cause="Audiovisual ausente com pin exigido.",
            fix="Replano sem SFX inválido.",
            path="audiovisual",
            before=None,
            after=None,
        )
    catalog = {i["id"]: i for i in context.get("sound_library", {}).get("items", [])}
    for sound in design.sounds:
        if sound.candidate_id not in catalog or catalog[sound.candidate_id].get("license") != "CC0-1.0":
            repaired = plan.model_copy(
                update={"audiovisual": _omit_sound(design, sound, "Licença/id fora do pin CC0.")}
            )
            return repaired, PlanRepairReceipt(
                code="MOTION_EDITORIAL_SOUND_PIN_REQUIRED",
                kind="local",
                title="SFX sem pin omitido",
                cause=f"{sound.candidate_id} fora do catálogo CC0 pinado.",
                fix="Movido para omitted_sounds.",
                path="audiovisual.omitted_sounds",
                before=sound.candidate_id,
                after="omitted",
            )
    return None, PlanRepairReceipt(
        code="MOTION_EDITORIAL_SOUND_PIN_REQUIRED",
        kind="ai_replan",
        title="SFX sem pin",
        cause="Nenhum SFX inválido encontrado para omitir.",
        fix="Replano.",
        path="audiovisual.sounds",
        before=None,
        after=None,
    )


def _repair_edl_cosmetic(plan: PlanLike, code: str) -> tuple[PlanLike | None, PlanRepairReceipt]:
    motion = plan.motion_plan
    if motion is None or len(motion.scenes) < 2:
        return None, PlanRepairReceipt(
            code=code,
            kind="ai_replan",
            title="EDL cosmético",
            cause="Sem cenas suficientes para ajustar crop no handoff.",
            fix="Replano com mudança real de enquadramento.",
            path="motion_plan.scenes",
            before=None,
            after=None,
        )
    scenes = list(motion.scenes)
    fixes: list[str] = []
    before_scales: list[float] = []
    after_scales: list[float] = []
    for index, (before_scene, after_scene) in enumerate(zip(scenes, scenes[1:], strict=False)):
        left = before_scene.video_layout.edit if before_scene.video_layout else None
        right = after_scene.video_layout.edit if after_scene.video_layout else None
        if left is None or right is None or before_scene.video_layout is None or after_scene.video_layout is None:
            continue
        if code == "MOTION_EDITORIAL_EDL_COSMETIC" and perceptible_handoff(before_scene, after_scene):
            continue
        delta = max(abs(getattr(left.crop_to, key) - getattr(right.crop_from, key)) for key in ("scale", "x", "y"))
        changed_layout = before_scene.video_layout.mode != after_scene.video_layout.mode
        if delta >= EDL_CROP_DELTA or changed_layout or left.source_out_ms != right.source_in_ms:
            continue
        new_scale = min(1.35, round(left.crop_to.scale + EDL_CROP_DELTA, 4))
        if new_scale <= left.crop_to.scale:
            new_scale = max(1.0, round(left.crop_to.scale - EDL_CROP_DELTA, 4))
        if abs(new_scale - left.crop_to.scale) < EDL_CROP_DELTA - 1e-9:
            continue
        before_scales.append(left.crop_to.scale)
        after_scales.append(new_scale)
        new_crop = left.crop_to.model_copy(update={"scale": new_scale})
        new_edit = left.model_copy(update={"crop_to": new_crop})
        new_layout = before_scene.video_layout.model_copy(update={"edit": new_edit})
        scenes[index] = before_scene.model_copy(update={"video_layout": new_layout})
        fixes.append(f"{before_scene.id}:{left.crop_to.scale}→{new_scale}")
    if not fixes:
        return None, PlanRepairReceipt(
            code=code,
            kind="ai_replan",
            title="EDL cosmético",
            cause="Nenhum handoff cosmético ajustável.",
            fix="Replano com EDL editorial.",
            path="motion_plan.scenes",
            before=None,
            after=None,
        )
    repaired = plan.model_copy(update={"motion_plan": motion.model_copy(update={"scenes": tuple(scenes)})})
    return repaired, PlanRepairReceipt(
        code=code,
        kind="local",
        title="EDL com crop perceptível",
        cause="Handoff contínuo com crop idêntico (delta < 0.04).",
        fix="; ".join(fixes),
        path="motion_plan.scenes.video_layout.edit.crop_to.scale",
        before=before_scales,
        after=after_scales,
    )


def _repair_duration(plan: PlanLike, context: dict[str, Any]) -> tuple[PlanLike | None, PlanRepairReceipt]:
    motion = plan.motion_plan
    if motion is None:
        return None, PlanRepairReceipt(
            code="MOTION_PLAN_DURATION_CHANGED",
            kind="ai_replan",
            title="Duração divergente",
            cause="Plano sem motion_plan.",
            fix="Replano.",
            path="motion_plan.duration_ms",
            before=None,
            after=None,
        )
    output_ms = (context.get("output") or {}).get("duration_ms")
    source_ms = (context.get("source") or {}).get("duration_ms")
    expected = int(output_ms or source_ms or 0)
    if not expected or motion.duration_ms == expected:
        return None, PlanRepairReceipt(
            code="MOTION_PLAN_DURATION_CHANGED",
            kind="ai_replan",
            title="Duração divergente",
            cause="Sem duração alvo ou já alinhada.",
            fix="Replano.",
            path="motion_plan.duration_ms",
            before=motion.duration_ms,
            after=expected or None,
        )
    repaired = plan.model_copy(update={"motion_plan": motion.model_copy(update={"duration_ms": expected})})
    return repaired, PlanRepairReceipt(
        code="MOTION_PLAN_DURATION_CHANGED",
        kind="local",
        title="Duração alinhada",
        cause=f"duration_ms do plano ({motion.duration_ms}) ≠ request ({expected}).",
        fix=f"Clamp duration_ms → {expected}.",
        path="motion_plan.duration_ms",
        before=motion.duration_ms,
        after=expected,
    )


def _repair_style(plan: PlanLike, context: dict[str, Any]) -> tuple[PlanLike | None, PlanRepairReceipt]:
    motion = plan.motion_plan
    if motion is None or motion.style_id is None:
        return None, PlanRepairReceipt(
            code="MOTION_PLAN_STYLE_UNAVAILABLE",
            kind="ai_replan",
            title="Style indisponível",
            cause="Sem style_id para limpar.",
            fix="Replano.",
            path="motion_plan.style_id",
            before=None,
            after=None,
        )
    allowed = {item["id"] for item in context.get("styles", [])}
    if motion.style_id in allowed:
        return None, PlanRepairReceipt(
            code="MOTION_PLAN_STYLE_UNAVAILABLE",
            kind="ai_replan",
            title="Style indisponível",
            cause="style_id já está no kit.",
            fix="Replano.",
            path="motion_plan.style_id",
            before=motion.style_id,
            after=None,
        )
    repaired = plan.model_copy(update={"motion_plan": motion.model_copy(update={"style_id": None})})
    return repaired, PlanRepairReceipt(
        code="MOTION_PLAN_STYLE_UNAVAILABLE",
        kind="local",
        title="Style removido",
        cause=f"style_id {motion.style_id} fora do kit.",
        fix="style_id=null.",
        path="motion_plan.style_id",
        before=motion.style_id,
        after=None,
    )


def _repair_asset(
    plan: PlanLike, context: dict[str, Any], asset_ids: set[str]
) -> tuple[PlanLike | None, PlanRepairReceipt]:
    motion = plan.motion_plan
    if motion is None:
        return None, PlanRepairReceipt(
            code="MOTION_PLAN_ASSET_UNAVAILABLE",
            kind="ai_replan",
            title="Asset inventado",
            cause="Sem motion_plan.",
            fix="Replano.",
            path="motion_plan.scenes.elements",
            before=None,
            after=None,
        )
    scenes = []
    removed = None
    for scene in motion.scenes:
        elements = []
        for element in scene.elements:
            if element.asset_id is not None and element.asset_id not in asset_ids:
                removed = element.asset_id
                continue
            elements.append(element)
        if not elements:
            return None, PlanRepairReceipt(
                code="MOTION_PLAN_ASSET_UNAVAILABLE",
                kind="ai_replan",
                title="Asset inventado",
                cause="Remover o asset esvazaria a cena.",
                fix="Replano.",
                path=f"motion_plan.scenes[{scene.id}].elements",
                before=removed,
                after=None,
            )
        scenes.append(scene.model_copy(update={"elements": tuple(elements)}))
    if removed is None:
        return None, PlanRepairReceipt(
            code="MOTION_PLAN_ASSET_UNAVAILABLE",
            kind="ai_replan",
            title="Asset inventado",
            cause="Nenhum asset ilegal encontrado.",
            fix="Replano.",
            path="motion_plan.scenes.elements",
            before=None,
            after=None,
        )
    repaired = plan.model_copy(update={"motion_plan": motion.model_copy(update={"scenes": tuple(scenes)})})
    return repaired, PlanRepairReceipt(
        code="MOTION_PLAN_ASSET_UNAVAILABLE",
        kind="local",
        title="Asset ilegal removido",
        cause=f"asset_id {removed} fora do inventário autorizado.",
        fix="Elemento com asset ilegal removido do plano.",
        path="motion_plan.scenes.elements",
        before=removed,
        after="removed",
    )


def _repair_anchor(plan: PlanLike, context: dict[str, Any]) -> tuple[PlanLike | None, PlanRepairReceipt]:
    from app.services.motion_editorial import anchor_matches_cue, transcript_cues, transcript_supports_phrase

    motion = plan.motion_plan
    if motion is None:
        return None, PlanRepairReceipt(
            code="MOTION_SCENE_ANCHOR_UNVERIFIED",
            kind="ai_replan",
            title="Âncora sem transcrição",
            cause="Sem motion_plan.",
            fix="Replano com âncoras alinhadas aos cues.",
            path="motion_plan.scenes.scene_record.source",
            before=None,
            after=None,
        )
    transcript = context.get("transcript") if isinstance(context.get("transcript"), dict) else {}
    cues = transcript_cues(transcript)
    scenes = list(motion.scenes)
    before: Any = None
    after: Any = None
    path = "motion_plan.scenes.scene_record.source"
    changed_scenes = 0
    for index, scene in enumerate(scenes):
        record = scene.scene_record
        if record is None:
            continue
        source = record.source
        kept = tuple(
            anchor for anchor in source.anchors if anchor.confidence == "estimated" and anchor_matches_cue(anchor, cues)
        )
        phrase = source.phrase if transcript_supports_phrase(source.phrase, transcript) else ""
        if kept == source.anchors and phrase == source.phrase:
            continue
        if before is None:
            before = {"anchors": len(source.anchors), "phrase": source.phrase or None}
            path = f"motion_plan.scenes[{scene.id}].scene_record.source"
        after = {"anchors": len(kept), "phrase": phrase or None}
        scenes[index] = scene.model_copy(
            update={
                "scene_record": record.model_copy(
                    update={"source": source.model_copy(update={"anchors": kept, "phrase": phrase})}
                )
            }
        )
        changed_scenes += 1
    if changed_scenes == 0:
        # Last-resort local: strip every source phrase/anchor so the gate can pass.
        for index, scene in enumerate(scenes):
            record = scene.scene_record
            if record is None or (not record.source.anchors and not record.source.phrase):
                continue
            if before is None:
                before = {"anchors": len(record.source.anchors), "phrase": record.source.phrase or None}
                path = f"motion_plan.scenes[{scene.id}].scene_record.source"
            after = {"anchors": 0, "phrase": None}
            scenes[index] = scene.model_copy(
                update={
                    "scene_record": record.model_copy(
                        update={"source": record.source.model_copy(update={"anchors": (), "phrase": ""})}
                    )
                }
            )
            changed_scenes += 1
        if changed_scenes == 0:
            return None, PlanRepairReceipt(
                code="MOTION_SCENE_ANCHOR_UNVERIFIED",
                kind="ai_replan",
                title="Âncora sem transcrição",
                cause="Nenhuma âncora/frase desalinhada reparável localmente.",
                fix="Replano com âncoras estimated nos cues ou phrase vazia.",
                path=path,
                before=None,
                after=None,
            )
    repaired = plan.model_copy(update={"motion_plan": motion.model_copy(update={"scenes": tuple(scenes)})})
    return repaired, PlanRepairReceipt(
        code="MOTION_SCENE_ANCHOR_UNVERIFIED",
        kind="local",
        title="Âncoras alinhadas à transcrição",
        cause="Âncora verified/fora dos cues ou phrase sem suporte na transcrição.",
        fix=f"Mantém âncoras estimated nos cues; limpa phrase sem match ({changed_scenes} cena(s)).",
        path=path,
        before=before,
        after=after,
    )


def _repair_state_progression(plan: PlanLike, context: dict[str, Any]) -> tuple[PlanLike | None, PlanRepairReceipt]:
    motion = plan.motion_plan
    if motion is None:
        return None, PlanRepairReceipt(
            code="MOTION_VIDEO_STATE_PROGRESSION_REQUIRED",
            kind="ai_replan",
            title="Estados de cena incompletos",
            cause="Sem motion_plan.",
            fix="Replano com states causais por cena.",
            path="motion_plan.scenes.scene_record.concept.states",
            before=None,
            after=None,
        )
    scenes = list(motion.scenes)
    before: Any = None
    after: Any = None
    path = "motion_plan.scenes.scene_record.concept.states"
    changed = False
    for index, scene in enumerate(scenes):
        record = scene.scene_record
        if record is None:
            return None, PlanRepairReceipt(
                code="MOTION_VIDEO_STATE_PROGRESSION_REQUIRED",
                kind="ai_replan",
                title="Estados de cena incompletos",
                cause=f"Cena {scene.id} sem scene_record.",
                fix="Replano com scene_record e states.",
                path=f"motion_plan.scenes[{scene.id}].scene_record",
                before=None,
                after=None,
            )
        states = list(record.concept.states)
        invalid = (
            len(states) < 2
            or len({s.id for s in states}) != len(states)
            or states[0].delta_from_prev is not None
            or any(not state.delta_from_prev for state in states[1:])
        )
        if not invalid:
            continue
        before = [s.model_dump(mode="json") for s in states]
        fixed: list[SceneState] = []
        if states:
            fixed.append(states[0].model_copy(update={"delta_from_prev": None}))
            for offset, state in enumerate(states[1:], start=1):
                state_id = state.id if state.id not in {s.id for s in fixed} else f"s{offset}"
                delta = state.delta_from_prev or "Reveal detail"
                fixed.append(state.model_copy(update={"id": state_id, "delta_from_prev": delta}))
        if len(fixed) < 2:
            used = {s.id for s in fixed}
            first = fixed[0] if fixed else SceneState(id="a", delta_from_prev=None)
            if not fixed:
                fixed.append(first)
            second_id = "b" if "b" not in used | {first.id} else "progress"
            fixed.append(SceneState(id=second_id, delta_from_prev="Reveal detail"))
        after = [s.model_dump(mode="json") for s in fixed]
        path = f"motion_plan.scenes[{scene.id}].scene_record.concept.states"
        concept = record.concept.model_copy(update={"states": tuple(fixed)})
        scenes[index] = scene.model_copy(update={"scene_record": record.model_copy(update={"concept": concept})})
        changed = True
        break
    if not changed:
        return None, PlanRepairReceipt(
            code="MOTION_VIDEO_STATE_PROGRESSION_REQUIRED",
            kind="ai_replan",
            title="Estados de cena incompletos",
            cause="Nenhuma cena com states reparáveis localmente.",
            fix="Replano com ≥2 states e deltas causais.",
            path=path,
            before=None,
            after=None,
        )
    repaired = plan.model_copy(update={"motion_plan": motion.model_copy(update={"scenes": tuple(scenes)})})
    return repaired, PlanRepairReceipt(
        code="MOTION_VIDEO_STATE_PROGRESSION_REQUIRED",
        kind="local",
        title="Estados de progressão completados",
        cause="scene_record.concept.states sem arco causal (≥2, 1º sem delta, demais com delta).",
        fix="Normaliza ids e deltas; completa o 2º estado quando faltar.",
        path=path,
        before=before,
        after=after,
    )


def repair_construction_plan(
    plan: PlanLike,
    context: dict[str, Any],
    code: str,
    *,
    asset_ids: set[str] | None = None,
) -> tuple[PlanLike | None, PlanRepairReceipt]:
    kind = classify(code)
    if code == "MOTION_PLANNED_TYPE_INVALID":
        from app.services.motion_planned_type import type_issues

        issues = type_issues(plan, context)
        return None, PlanRepairReceipt(
            code,
            "ai_replan",
            "Tipografia planejada",
            " | ".join(issues),
            "Revisar os elementos e as caixas identificados antes da implementação.",
            "scene_direction.scenes",
            issues,
            None,
        )
    if code == "MOTION_VIDEO_INTENTIONAL_MOTION_REQUIRED" and plan.motion_plan is not None:
        from app.services.motion_progression import attention_gap

        version = context.get("visual_progression_contract", {}).get("version", "")
        scenes = plan.motion_plan.scenes
        gaps = {
            s.id: gap for i, s in enumerate(scenes) if (gap := attention_gap(s, version, scenes[i - 1] if i else None))
        }
        opening = scenes[0]
        if gaps == {opening.id: "reenquadramento declarado com crop imóvel"}:
            layout = opening.video_layout
            edit = layout.edit
            if layout.mode == "cover" and edit.crop_to.scale >= 1.06:
                full = edit.crop_to.model_copy(update={"scale": 1.0, "x": 0.0, "y": 0.0})
                updated = layout.model_copy(update={"edit": edit.model_copy(update={"crop_from": full})})
                motion = plan.motion_plan.model_copy(update={"scenes": (
                    opening.model_copy(update={"video_layout": updated}), *scenes[1:],
                )})
                return plan.model_copy(update={"motion_plan": motion}), PlanRepairReceipt(
                    code, "local", "Reenquadramento da abertura", gaps[opening.id],
                    "Iniciar na fonte inteira e aproximar até o destino declarado.",
                    "motion_plan.scenes[0].video_layout.edit.crop_from",
                    edit.crop_from.model_dump(), full.model_dump(),
                )
        fix = (
            "Escolha ação da fonte, corte, reenquadramento ou arco gráfico coerente com o brief."
            if version == "motion-progression-v3"
            else "Declare enter, mudança de estado e hold em um elemento visual."
        )
        return None, PlanRepairReceipt(
            code,
            "ai_replan",
            "Direção de atenção",
            " | ".join(f"{key}: {value}" for key, value in gaps.items()),
            fix,
            "motion_plan.scenes",
            gaps,
            None,
        )
    if kind == "fail_closed":
        return None, PlanRepairReceipt(
            code=code,
            kind="fail_closed",
            title="Erro de contrato/config",
            cause="Não é seguro mutar o plano.",
            fix="Corrigir configuração ou material; não há reparo automático.",
            path="",
            before=None,
            after=None,
        )
    if code in {"MOTION_EDITORIAL_SOUND_ACTION_REQUIRED", "MOTION_SOUND_ACTION_INVALID"}:
        return _repair_sound_action(plan, context, code=code)
    if code in {
        "MOTION_EDITORIAL_SOUND_PIN_REQUIRED",
        "MOTION_VIDEO_SOUND_LICENSE_REQUIRED",
    }:
        return _repair_sound_pin(plan, context)
    if code in {"MOTION_EDITORIAL_EDL_COSMETIC", "MOTION_VIDEO_EDL_COSMETIC"}:
        return _repair_edl_cosmetic(plan, code)
    if code == "MOTION_VIDEO_CROP_UNSAFE" and isinstance(plan, MotionConstructionPlan) and plan.motion_plan:
        scenes = []
        before = {}
        after = {}
        for scene in plan.motion_plan.scenes:
            layout = scene.video_layout
            edit = layout.edit if layout else None
            if layout and edit and edit.crop_from == edit.crop_to:
                crop = edit.crop_from
                # A static 1x shot has exactly one translation that covers its viewport.
                # Leave authored zooms and animated trajectories to direction.
                if crop.scale == 1 and (crop.x or crop.y):
                    centered = crop.model_copy(update={"x": 0.0, "y": 0.0})
                    before[scene.id] = crop.model_dump()
                    after[scene.id] = centered.model_dump()
                    edit = edit.model_copy(update={"crop_from": centered, "crop_to": centered})
                    scene = scene.model_copy(update={"video_layout": layout.model_copy(update={"edit": edit})})
            scenes.append(scene)
        if before:
            motion = plan.motion_plan.model_copy(update={"scenes": tuple(scenes)})
            return plan.model_copy(update={"motion_plan": motion}), PlanRepairReceipt(
                code,
                "local",
                "Enquadramento estático",
                "Deslocamento sem margem na escala 1×.",
                "Centralizar as duas pontas do recorte no viewport declarado.",
                "motion_plan.scenes[].video_layout.edit",
                before,
                after,
            )
    if code == "MOTION_PLAN_DURATION_CHANGED":
        return _repair_duration(plan, context)
    if code == "MOTION_PLAN_STYLE_UNAVAILABLE":
        return _repair_style(plan, context)
    if code == "MOTION_PLAN_ASSET_UNAVAILABLE":
        return _repair_asset(plan, context, asset_ids or set())
    if code == "MOTION_SCENE_ANCHOR_UNVERIFIED":
        return _repair_anchor(plan, context)
    if code == "MOTION_VIDEO_STATE_PROGRESSION_REQUIRED":
        return _repair_state_progression(plan, context)
    return None, PlanRepairReceipt(
        code=code,
        kind="ai_replan",
        title="Reparo local indisponível",
        cause=f"Código {code} exige nova construção criativa.",
        fix="Replano pago com o diagnóstico no feedback.",
        path="",
        before=None,
        after=None,
    )


def validate_construction_gates(
    plan: PlanLike, context: dict[str, Any], *, duration_ms: int, asset_ids: set[str]
) -> None:
    from app.services.motion_plan import validate_motion_plan
    from app.services.motion_planned_type import validate_planned_type

    validate_motion_plan(plan, context, duration_ms=duration_ms, asset_ids=asset_ids)
    validate_planned_type(plan, context)


def raise_repair_exhausted(receipts: list[PlanRepairReceipt]) -> None:
    last = receipts[-1].code if receipts else "MOTION_PLAN_REPAIR_EXHAUSTED"
    raise AuthError(last, 409)
