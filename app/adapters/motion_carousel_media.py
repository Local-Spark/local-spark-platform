"""Export frame-aligned standalone MP4s from the captured, reviewed timeline."""

from pathlib import Path

from app.adapters.motion_media import MAX_INPUT_BYTES, _command, _parse_probe
from app.services.auth import AuthError


async def export_page(master: Path, output: Path, start_ms: int, duration_ms: int) -> bytes:
    await _command(
        "ffmpeg",
        "-nostdin",
        "-v",
        "error",
        "-protocol_whitelist",
        "file,pipe",
        "-ss",
        f"{start_ms / 1000:.3f}",
        "-i",
        str(master),
        "-t",
        f"{duration_ms / 1000:.3f}",
        "-map",
        "0:v:0",
        "-map",
        "0:a:0?",
        "-c:v",
        "libx264",
        "-preset",
        "veryfast",
        "-crf",
        "17",
        "-pix_fmt",
        "yuv420p",
        "-c:a",
        "aac",
        "-movflags",
        "+faststart",
        "-fs",
        str(MAX_INPUT_BYTES),
        str(output),
        output_limit=1024,
    )
    probe = await _command(
        "ffprobe",
        "-v",
        "error",
        "-protocol_whitelist",
        "file,pipe",
        "-show_format",
        "-show_streams",
        "-of",
        "json",
        str(output),
        output_limit=131072,
    )
    info = _parse_probe(probe)
    if (
        (info.width, info.height, info.fps) != (1080, 1350, 30)
        or abs(info.duration_seconds * 1000 - duration_ms) > 34
        or not 0 < output.stat().st_size <= MAX_INPUT_BYTES
    ):
        raise AuthError("MOTION_CAROUSEL_PAGE_INVALID", 409)
    return output.read_bytes()
