"""Output dimensions shared by the model, storyboard capture and final encoder."""

from typing import TypedDict

from app.services.auth import AuthError


class MotionRenderProfile(TypedDict):
    width: int
    height: int
    fps: int
    duration_ms: int


def render_profile(context: dict, duration_ms: int) -> MotionRenderProfile:
    # Old checkpoints predate the format field and used the vertical Reel encoder.
    format = context.get("request", {}).get("format", "reel")
    if format == "carousel_motion":
        pages = 1 if context["request"].get("carousel_page") else context["request"].get("carousel_pages", 1)
        if duration_ms % pages or not 5000 <= duration_ms // pages <= 8000:
            raise AuthError("MOTION_CAROUSEL_PAGE_DURATION_INVALID", 409)
        width, height = 1080, 1350
    elif format in {"reel", "story_video"}:
        width, height = 720, 1280
    else:
        raise AuthError("MOTION_SKILL_FORMAT_INVALID", 409)
    return {"width": width, "height": height, "fps": 30, "duration_ms": duration_ms}
