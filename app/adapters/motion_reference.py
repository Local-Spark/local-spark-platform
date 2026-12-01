"""Compare decoded video with the frozen reference using half-second motion energy buckets."""

import hashlib
import re
import tempfile
from collections import defaultdict
from pathlib import Path
from typing import Any

from app.adapters.material_media import MaterialError
from app.adapters.motion_html_renderer import RenderAsset
from app.adapters.motion_media import MAX_INPUT_BYTES, _command


async def measure_movement(data: bytes, sha256: str) -> dict[str, Any]:
    if not 0 < len(data) <= MAX_INPUT_BYTES or hashlib.sha256(data).hexdigest() != sha256:
        raise MaterialError("MOTION_REFERENCE_INPUT_CHANGED")
    with tempfile.TemporaryDirectory(prefix="motion-energy-") as folder:
        path = Path(folder) / "video.mp4"
        path.write_bytes(data)
        raw = await _command(
            "ffmpeg",
            "-nostdin",
            "-v",
            "error",
            "-protocol_whitelist",
            "file,pipe",
            "-f",
            "mov",
            "-i",
            str(path),
            "-t",
            "60",
            "-an",
            "-vf",
            "fps=30,scale=192:108,tblend=all_mode=difference,signalstats,"
            "metadata=print:key=lavfi.signalstats.YAVG:file=-",
            "-f",
            "null",
            "-",
            output_limit=512 * 1024,
        )
    buckets: dict[int, list[float]] = defaultdict(list)
    for t, energy in re.findall(rb"pts_time:([\d.]+)[^\n]*\nlavfi.signalstats.YAVG=([\d.]+)", raw):
        buckets[round(float(t) * 2)].append(float(energy))
    if not buckets:
        return {"status": "insufficient_frames"}
    levels = {k: sum(values) / len(values) for k, values in buckets.items()}
    ordered = sorted(levels.values())
    peak, median = ordered[-1], ordered[len(ordered) // 2]
    return {
        "status": "measured",
        "amplitude": round(peak / median, 2) if median else None,
        "near_still_fraction": round(sum(v < max(peak, 1e-6) * 0.1 for v in ordered) / len(ordered), 3),
        "peak_times_s": [k / 2 for k, value in levels.items() if peak and value > peak * 0.6],
    }


async def isolated_music_pcm(assets: tuple[RenderAsset, ...], soundtrack: dict[str, Any], duration_ms: int) -> bytes:
    """Reconstruct only the music contribution with the same v3 trims, fades and key signal."""
    tracks = soundtrack["tracks"]
    duck = soundtrack.get("ducking")
    selected = [t for t in tracks if t["role"] == "music" or (duck and t["role"] == "original")]
    if not 0 < len(selected) <= 16 or not 0 < duration_ms <= 60000:
        raise MaterialError("MOTION_REFERENCE_AUDIO_INVALID")
    available = {a.id: a for a in assets}
    args, filters = [], []
    groups: dict[str, list[str]] = {"original": [], "music": []}
    with tempfile.TemporaryDirectory(prefix="motion-music-review-") as folder:
        files: dict[str, Path] = {}
        for i, track in enumerate(selected):
            asset = available[track["asset_id"]]
            if asset.id not in files:
                path = Path(folder) / str(i)
                path.write_bytes(asset.data)
                files[asset.id] = path
            args.extend(["-protocol_whitelist", "file,pipe", "-i", str(files[asset.id])])
            start = int(track["trim_start_ms"]) / 1000
            length = int(track["trim_end_ms"]) / 1000 - start
            chain = f"[{i}:a]atrim=start={start:.3f}:duration={length:.3f},asetpts=PTS-STARTPTS"
            chain += f",volume={float(track['volume']):.6f}"
            for mode, field in (("in", "fade_in_ms"), ("out", "fade_out_ms")):
                fade = int(track[field]) / 1000
                if fade:
                    begin = 0 if mode == "in" else length - fade
                    chain += f",afade=t={mode}:st={begin:.3f}:d={fade:.3f}"
            filters.append(chain + f",adelay={int(track['offset_ms'])}:all=1[t{i}]")
            groups[track["role"]].append(f"[t{i}]")
        music = groups["music"]
        if duck:
            originals = groups["original"]
            keys = "".join(f"[key{i}]" for i in range(len(music)))
            filters.append(
                "".join(originals) + f"amix=inputs={len(originals)}:normalize=0,apad,"
                f"atrim=duration={duration_ms / 1000:.3f},asplit={len(music)}{keys}"
            )
            for i, label in enumerate(music):
                filters.append(
                    f"{label}[key{i}]sidechaincompress=threshold={float(duck['threshold'])}:"
                    f"ratio={float(duck['ratio'])}:attack={int(duck['attack_ms'])}:"
                    f"release={int(duck['release_ms'])}[bed{i}]"
                )
            music = [f"[bed{i}]" for i in range(len(music))]
        filters.append(
            "".join(music) + f"amix=inputs={len(music)}:normalize=0,apad,atrim=duration={duration_ms / 1000:.3f}[bed]"
        )
        return await _command(
            "ffmpeg",
            "-nostdin",
            "-v",
            "error",
            *args,
            "-filter_complex",
            ";".join(filters),
            "-map",
            "[bed]",
            "-ac",
            "1",
            "-ar",
            "16000",
            "-f",
            "s16le",
            "pipe:1",
            output_limit=1920000,
        )
