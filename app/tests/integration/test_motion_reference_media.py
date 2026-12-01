"""Decode a synthetic render and compare the post-mix music contribution locally."""

import hashlib
import subprocess
from types import SimpleNamespace

from app.adapters.motion_html_renderer import RenderAsset
from app.services.motion_reference_review import reference_review


async def test_encoded_video_and_music_evidence(tmp_path):
    video = tmp_path / "synthetic.mp4"
    subprocess.run(
        [
            "ffmpeg",
            "-nostdin",
            "-v",
            "error",
            "-f",
            "lavfi",
            "-i",
            "testsrc2=size=96x160:rate=30",
            "-f",
            "lavfi",
            "-i",
            "sine=frequency=220",
            "-t",
            "1",
            "-c:v",
            "libx264",
            "-c:a",
            "aac",
            str(video),
        ],
        check=True,
    )
    data = video.read_bytes()
    sha = hashlib.sha256(data).hexdigest()
    asset = RenderAsset("assets/source.mp4", "video/mp4", data, sha)
    rendered = SimpleNamespace(mp4=data, sha256=sha)
    prepared = SimpleNamespace(
        duration_ms=1000, assets=(asset,), context={"creative_brief": {"motion_reference": {"slug": "test"}}}
    )
    track = dict(asset_id=asset.id, offset_ms=0, trim_start_ms=0, trim_end_ms=1000, fade_in_ms=0, fade_out_ms=0)
    mix = {
        "version": "motion-audio-v3",
        "tracks": [{**track, "role": "original", "volume": 1}, {**track, "role": "music", "volume": 0.1}],
        "ducking": None,
    }
    result = await reference_review(rendered, prepared, mix)
    assert result["movement"]["status"] == "measured"
    assert -21 < result["audio"]["music_relative_to_mix_db"] < -19
    assert result["audio"]["listening"] == "unverified"
