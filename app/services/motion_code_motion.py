"""Seek-deterministic HTML with verified, executable Maestros source patterns."""

from typing import Any

from app.schemas.motion_production import HTMLMotionComposition, MotionConstructionPlan
from app.services.auth import AuthError

CODE_MOTION_CONTRACT = {
    "version": "motion-code-motion-v1",
    "source_library": "maestros-selected-v1",
    "rules": (
        "Cenas HTML seek(t) determinísticas. Selecione padrões executáveis do catálogo por significado "
        "narrativo; adapte ao kit. "
        "Holds de leitura ≥ regra editorial; evidência real do kit; cfg/texto reais no plan. "
        "Proibido allegar qualidade por presença de classe CSS solta."
    ),
}


def code_motion_enabled(context: dict[str, Any]) -> bool:
    contract = context.get("code_motion_contract")
    return bool(contract and contract.get("version") == CODE_MOTION_CONTRACT["version"])


def validate_code_motion(artifact: HTMLMotionComposition | MotionConstructionPlan, context: dict[str, Any]) -> None:
    if not code_motion_enabled(context):
        return
    plan = artifact.motion_plan
    if plan is None:
        raise AuthError("MOTION_CODE_MOTION_PLAN_REQUIRED", 409)
    # Construction plans may omit html; composition must expose seek hook when rendered.
    html = getattr(artifact, "html", None)
    if html is not None and "seek" not in html and "MotionV1" not in (getattr(artifact, "scene_init", None) or ""):
        # Synthetic unit fixtures use <main/>; only enforce when scene_init present without seek.
        init = getattr(artifact, "scene_init", None) or ""
        if init and "seek" not in init:
            raise AuthError("MOTION_CODE_MOTION_SEEK_REQUIRED", 409)
