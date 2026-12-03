import pytest

from app.services.auth import AuthError
from app.services.motion_render_profile import render_profile


@pytest.mark.parametrize("format", ["story_video", "reel", None])
def test_vertical_profile_preserves_existing_checkpoints(format):
    context = {"request": {"format": format}} if format else {}
    assert render_profile(context, 12500) == {"width": 720, "height": 1280, "fps": 30, "duration_ms": 12500}


@pytest.mark.parametrize("duration", [5000, 6500, 8000])
def test_carousel_page_uses_its_own_encoding_profile(duration):
    assert render_profile({"request": {"format": "carousel_motion"}}, duration) == {
        "width": 1080,
        "height": 1350,
        "fps": 30,
        "duration_ms": duration,
    }


@pytest.mark.parametrize("duration", [4999, 8001])
def test_carousel_page_rejects_duration_outside_brief(duration):
    with pytest.raises(AuthError, match="MOTION_CAROUSEL_PAGE_DURATION_INVALID"):
        render_profile({"request": {"format": "carousel_motion"}}, duration)


def test_unknown_format_has_no_default_encoder():
    with pytest.raises(AuthError, match="MOTION_SKILL_FORMAT_INVALID"):
        render_profile({"request": {"format": "story"}}, 5000)
