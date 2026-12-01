"""Maestros-style doctor: admit only when local deps for the lab path are present."""

from __future__ import annotations

import shutil
from pathlib import Path
from typing import Any

from app.core.config import Settings
from app.services.auth import AuthError

PREFLIGHT_CONTRACT = {
    "version": "motion-preflight-v1",
    "rules": (
        "Antes de pagar plano/render: Temporal alcançável quando worker ativo, ffmpeg no PATH, "
        "imagem/renderer configurados se motion_renderer_image setado, scratch gravável. "
        "Falha → MOTION_PREFLIGHT_FAILED com detalhe allowlisted; sem inventar deps."
    ),
}


def preflight_enabled(context: dict[str, Any]) -> bool:
    contract = context.get("preflight_contract")
    return bool(contract and contract.get("version") == PREFLIGHT_CONTRACT["version"])


def run_preflight(settings: Settings, context: dict[str, Any]) -> dict[str, Any]:
    if not preflight_enabled(context):
        return {"status": "skipped"}
    problems: list[str] = []
    if shutil.which("ffmpeg") is None:
        problems.append("ffmpeg_missing")
    if shutil.which("ffprobe") is None:
        problems.append("ffprobe_missing")
    image = getattr(settings, "motion_renderer_image", None)
    if image and not str(image).strip():
        problems.append("renderer_image_blank")
    scratch = getattr(settings, "motion_renderer_scratch_directory", None)
    if scratch:
        path = Path(scratch)
        try:
            path.mkdir(parents=True, exist_ok=True)
            probe = path / ".preflight-write"
            probe.write_text("ok", encoding="utf-8")
            probe.unlink(missing_ok=True)
        except OSError:
            problems.append("scratch_unwritable")
    if problems:
        raise AuthError("MOTION_PREFLIGHT_FAILED", 409)
    return {"status": "ok", "ffmpeg": True, "ffprobe": True}
