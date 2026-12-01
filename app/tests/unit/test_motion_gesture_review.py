import base64
import hashlib
import io
from types import SimpleNamespace

import pytest
from PIL import Image

from app.adapters.motion_html_renderer import RenderedFrame
from app.schemas.motion_plan import VideoViewport
from app.services.motion_code_styles import stroke_overlay_example
from app.services.motion_gallery import capture_brief
from app.services.motion_gesture_review import gesture_indices, gesture_strips
from app.tests.unit.test_motion_gallery import context


def example():
    box = VideoViewport(x=0.5, y=0, width=0.5, height=1)
    beat = SimpleNamespace(
        start_ms=0, end_ms=120, phase="transform", start_state="open", end_state="closed", trajectory="arc"
    )
    layer = SimpleNamespace(element_id="mark", box=box)
    design = SimpleNamespace(layers=[layer])
    element = SimpleNamespace(role="graphic", id="mark", beats=[beat])
    scene = SimpleNamespace(id="opening", video_layout=SimpleNamespace(design=design), elements=[element])
    return SimpleNamespace(motion_plan=SimpleNamespace(scenes=[scene]))


def sample(ms, color):
    im = Image.new("RGB", (40, 20), "black")
    im.paste(color, (20, 0, 40, 20))
    buf = io.BytesIO()
    im.save(buf, "PNG")
    png = buf.getvalue()
    return RenderedFrame(ms, png, hashlib.sha256(png).hexdigest())


def test_region_is_cropped_from_actual_frames_and_ordered_in_time():
    frames = (sample(100, "white"), sample(0, "red"), sample(180, "blue"))
    assert list(gesture_indices(example())) == [[0, 1, 3]]
    (item,) = gesture_strips(example(), frames)
    assert [f["ms"] for f in item["samples"]] == [0, 100]
    with Image.open(io.BytesIO(base64.b64decode(item["jpeg"]))) as im:
        assert im.size == (320, 160)
        assert im.getpixel((80, 80))[0] > 240
        assert min(im.getpixel((240, 80))) > 240
    assert "jpeg" not in gesture_strips(example(), frames[:1])[0]
    with pytest.raises(ValueError, match="MOTION_AI_EVIDENCE_INVALID"):
        gesture_strips(example(), (frames[0], RenderedFrame(0, frames[1].png, "wrong")))


def test_gesture_is_enabled_on_new_briefs_only():
    ctx = context()
    fresh = capture_brief(ctx, "run", "now")
    assert fresh["code_motion_contract"]["gesture_review"] == "scene-gesture-v1"
    assert "stroke-dashoffset" in stroke_overlay_example()
    del fresh["code_motion_contract"]["gesture_review"]
    preserved = capture_brief(ctx, "run", "then", previous=fresh)
    assert "gesture_review" not in preserved["code_motion_contract"]
