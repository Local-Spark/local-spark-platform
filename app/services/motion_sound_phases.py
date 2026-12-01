"""Sound design phases: bed + drop + optional riser/click only when licensed pins exist."""

from typing import Any

from app.schemas.motion_production import HTMLMotionComposition, MotionConstructionPlan
from app.services.auth import AuthError
from app.services.motion_editorial_sound import sound_status

SOUND_PHASE_CONTRACT = {
    "version": "motion-sound-phases-v1",
    "rules": (
        "Fases: music bed (mood) → drop após hook → SFX de ação pinados → riser/click só se "
        "CC0 pinado (senão skipped_no_licensed_pin). listening permanece not_checked até escuta humana. "
        "Não exigir riser/click impossíveis."
    ),
}


def sound_phases_enabled(context: dict[str, Any]) -> bool:
    contract = context.get("sound_phase_contract")
    return bool(contract and contract.get("version") == SOUND_PHASE_CONTRACT["version"])


def validate_sound_phases(artifact: HTMLMotionComposition | MotionConstructionPlan, context: dict[str, Any]) -> None:
    if not sound_phases_enabled(context):
        return
    if context.get("editorial_sound_contract") is None:
        raise AuthError("MOTION_SOUND_PHASES_REQUIRE_EDITORIAL", 409)
    status = sound_status(artifact, context).get("sound_design") or {}
    for key in ("music_mood", "drop_ms", "riser", "click", "listening"):
        if key not in status:
            raise AuthError("MOTION_SOUND_PHASES_INCOMPLETE", 409)
    if status["listening"] not in {"not_checked", "passed", "failed"}:
        raise AuthError("MOTION_SOUND_PHASES_INCOMPLETE", 409)
