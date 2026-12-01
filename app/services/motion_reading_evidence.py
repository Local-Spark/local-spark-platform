"""Bind a local consecutive-frame measurement to the storyboard actually reviewed."""

import re

from app.services.auth import AuthError


def verify_reading_evidence(measurement, frames=None):
    start = measurement.get("first_frame")
    hashes = measurement.get("frame_hashes")
    if not (
        type(start) is int
        and start >= 0
        and isinstance(hashes, list)
        and 2 <= len(hashes) <= 1800 - start
        and all(isinstance(h, str) and re.fullmatch("[a-f0-9]{64}", h) for h in hashes)
    ):
        raise AuthError("MOTION_READING_EVIDENCE_INVALID", 409)
    end = start + len(hashes) - 1
    if frames is not None:
        observed = {f.frame_index: f.sha256 for f in frames if start <= f.frame_index <= end}
        if not {start, end} <= observed.keys() or any(h != hashes[i - start] for i, h in observed.items()):
            raise AuthError("MOTION_RECAPTURE_EVIDENCE_CHANGED", 409)
    return {
        "source": "operator_measured_consecutive_browser_frames",
        "fps": 30,
        "first_frame": start,
        "last_frame": end,
        "continuous_ms": round(len(hashes) * 1000 / 30),
        "observation": "Medição de estabilidade do texto de fechamento na captura local contínua, "
        "com correspondência dos PNGs amostrados na captura atual. Avalie a leitura nos quadros. "
        "Áudio, codificação e fluidez contínua são avaliados na etapa do MP4.",
    }
