"""Evidence for art direction; thresholds from a different film are advisory."""

import asyncio
from typing import Any

from app.adapters.material_media import FetchedMedia, MaterialError
from app.adapters.motion_html_renderer import RenderedMotion
from app.adapters.motion_inputs import PreparedMotionInput
from app.adapters.motion_media import decode_analysis_pcm
from app.adapters.motion_reference import isolated_music_pcm, measure_movement
from app.services.motion_sound_analysis import pcm_measurements


async def reference_review(
    rendered: RenderedMotion, prepared: PreparedMotionInput, soundtrack: dict[str, Any]
) -> dict[str, Any]:
    reference = prepared.context["creative_brief"]["motion_reference"]
    observations = {"reference": reference, "candidate_sha256": rendered.sha256}
    try:
        observations["movement"] = await measure_movement(rendered.mp4, rendered.sha256)
    except MaterialError as exc:
        observations["movement"] = {"status": "unavailable", "reason": exc.code}
    tracks = soundtrack.get("tracks", [])
    audio: dict[str, Any] = {"roles_in_mix": [t.get("role", "original") for t in tracks], "listening": "unverified"}
    if tracks:
        try:
            pcm = await decode_analysis_pcm(FetchedMedia(rendered.mp4, "video/mp4", rendered.sha256))
            measured = await asyncio.to_thread(pcm_measurements, pcm)
            audio.update({k: measured[k] for k in ("rms_dbfs", "sample_peak_dbfs", "samples_at_full_scale")})
            if "music" in audio["roles_in_mix"] and soundtrack.get("version") == "motion-audio-v3":
                bed = await isolated_music_pcm(prepared.assets, soundtrack, prepared.duration_ms)
                level = (await asyncio.to_thread(pcm_measurements, bed))["rms_dbfs"]
                audio["music_rms_dbfs_after_gain_and_duck"] = level
                if level is not None and audio["rms_dbfs"] is not None:
                    audio["music_relative_to_mix_db"] = round(level - audio["rms_dbfs"], 2)
        except MaterialError as exc:
            audio["measurement_error"] = exc.code
    observations["audio"] = audio
    observations["review_instruction"] = (
        "Compare picos e repousos com a referência e os quadros dos dois lados de cada corte. "
        "Localize o gesto que guia o olho e separe movimento da gravação de motion editorial. "
        "Diferença numérica isolada é aviso. Corrija composição no card, continuidade no corte e som na mixagem. "
        "Verifique equilíbrio pela contribuição musical após ganho e duck, contextualizando pausas e pedido. "
        "Se muito baixa, sinalize mixagem. RMS não comprova escuta nem inteligibilidade."
    )
    return observations
