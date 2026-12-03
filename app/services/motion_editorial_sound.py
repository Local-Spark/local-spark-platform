"""B3/D3 editorial cuts and action-bound licensed sound, preserving speech safety."""

from typing import Any

from app.schemas.motion_production import HTMLMotionComposition, MotionConstructionPlan
from app.services.auth import AuthError
from app.services.motion_progression import editorial_images, screen_handoff

SOUND_CONTRACT = {
    "version": "motion-editorial-sound-v1",
    "rules": "EDL aceita mudança de imagem editorial, janela, enquadramento ou intervalo de fonte na borda. "
    "Preserve gates de fala. Music bed segue music_mood, fade e duck sob voz. Drop após hook. "
    "SFX de ação só em beat enter/transform de objeto/vídeo/grafismo, nunca por palavra. "
    "Riser/click sem asset licenciado pinado são skip explícito, não requisito impossível. "
    "Áudio é remixado depois de cada render; escuta humana permanece necessária.",
}


def perceptible_handoff(before: Any, after: Any) -> bool:
    left, right = before.video_layout, after.video_layout
    if editorial_images(before) != editorial_images(after):
        return True
    if left.mode != right.mode or left.edit.source_out_ms != right.edit.source_in_ms:
        return True
    if any(
        abs(getattr(left.edit.crop_to, k) - getattr(right.edit.crop_from, k)) + 1e-9 >= 0.04
        for k in ("scale", "x", "y")
    ):
        return True
    if screen_handoff(before, after):
        return True
    a = left.design.viewport if left.design else None
    b = right.design.viewport if right.design else None
    return bool(
        a and b and any(abs(getattr(a, k) - getattr(b, k)) + 1e-9 >= 0.08 for k in ("x", "y", "width", "height"))
    )


def verify_editorial_sound(artifact: HTMLMotionComposition | MotionConstructionPlan, context: dict[str, Any]) -> None:
    if context.get("editorial_sound_contract") is None:
        return
    if context["editorial_sound_contract"].get("version") != SOUND_CONTRACT["version"]:
        raise AuthError("MOTION_EDITORIAL_SOUND_INVALID", 409)
    plan = artifact.motion_plan
    if plan is None:
        raise AuthError("MOTION_EDITORIAL_EDL_REQUIRED", 409)
    for before, after in zip(plan.scenes, plan.scenes[1:], strict=False):
        left = before.video_layout.edit if before.video_layout else None
        right = after.video_layout.edit if after.video_layout else None
        if left is None or right is None:
            raise AuthError("MOTION_EDITORIAL_EDL_REQUIRED", 409)
        if not perceptible_handoff(before, after):
            raise AuthError("MOTION_EDITORIAL_EDL_COSMETIC", 409)
    catalog = {i["id"]: i for i in context.get("sound_library", {}).get("items", [])}
    for sound in artifact.audiovisual.sounds if artifact.audiovisual else ():
        if sound.candidate_id not in catalog or catalog[sound.candidate_id].get("license") != "CC0-1.0":
            raise AuthError("MOTION_EDITORIAL_SOUND_PIN_REQUIRED", 409)
        on_action = any(
            abs(beat.start_ms - sound.offset_ms) <= 100
            for scene in plan.scenes
            for element in scene.elements
            if element.role != "text"
            for beat in element.beats
            if beat.phase in {"enter", "transform"}
        )
        if not on_action:
            raise AuthError("MOTION_EDITORIAL_SOUND_ACTION_REQUIRED", 409)


def sound_status(artifact: HTMLMotionComposition | MotionConstructionPlan, context: dict[str, Any]) -> dict[str, Any]:
    if context.get("editorial_sound_contract") is None:
        return {}
    assert artifact.motion_plan is not None
    catalog = {i["id"] for i in context.get("sound_library", {}).get("items", []) if i.get("license") == "CC0-1.0"}
    return {
        "sound_design": {
            "music_mood": context["creative_brief"]["envelope"]["music_mood"],
            "drop_ms": artifact.motion_plan.scenes[0].end_ms,
            "riser": "available_if_planned" if "hook-riser" in catalog else "skipped_no_licensed_pin",
            "click": "available_if_planned" if "transition-click" in catalog else "skipped_no_licensed_pin",
            "listening": "not_checked",
        }
    }
