"""Burned-in subtitle suppress windows when kinetic caption already carries the line."""

from typing import Any

from app.schemas.motion_production import HTMLMotionComposition, MotionConstructionPlan
from app.services.auth import AuthError

SUBTITLE_CONTRACT = {
    "version": "motion-subtitle-suppress-v1",
    "rules": (
        "Se caption cinética (elemento role=text em enter/hold legível) já exibe a fala, "
        "janelas de subtítulo queimado nessa faixa devem declarar suppress=true. "
        "Sem tracks de subtítulo no plano, o contrato é no-op. Não cobrir rosto (QCR) permanece separado."
    ),
}


def subtitle_enabled(context: dict[str, Any]) -> bool:
    contract = context.get("subtitle_contract")
    return bool(contract and contract.get("version") == SUBTITLE_CONTRACT["version"])


def kinetic_caption_windows(artifact: HTMLMotionComposition | MotionConstructionPlan) -> list[tuple[int, int]]:
    plan = artifact.motion_plan
    if plan is None:
        return []
    windows: list[tuple[int, int]] = []
    for scene in plan.scenes:
        for element in scene.elements:
            if element.role != "text":
                continue
            for beat in element.beats:
                if beat.phase in {"enter", "hold", "transform"} and beat.end_ms > beat.start_ms:
                    windows.append((beat.start_ms, beat.end_ms))
    return windows


def validate_subtitles(artifact: HTMLMotionComposition | MotionConstructionPlan, context: dict[str, Any]) -> None:
    if not subtitle_enabled(context):
        return
    tracks = context.get("subtitle_tracks") or []
    if not tracks:
        return
    captions = kinetic_caption_windows(artifact)
    for track in tracks:
        start = int(track.get("start_ms", -1))
        end = int(track.get("end_ms", -1))
        if end <= start:
            raise AuthError("MOTION_SUBTITLE_WINDOW_INVALID", 409)
        overlaps = any(not (end <= a or start >= b) for a, b in captions)
        if overlaps and not track.get("suppress"):
            raise AuthError("MOTION_SUBTITLE_SUPPRESS_REQUIRED", 409)
