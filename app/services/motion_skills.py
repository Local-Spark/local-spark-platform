"""Immutable motion-format skill snapshots; no production workflow is enabled here."""

import hashlib

from app.services.auth import AuthError
from app.services.instagram_skill_release import CURRENT, REGISTRY, RELEASE, SKILLS, read_skill

_STORY_HTML = CURRENT["html_story_video"]
_STORY_SOURCES = REGISTRY["composites"][_STORY_HTML]
_SKILLS = {name: value for name, value in SKILLS.items() if value[0] in {"reel", "story_video", "carousel_motion"}}
_FORMATS = {name: CURRENT[name] for name in ("reel", "story_video", "carousel_motion")}
_ASSETS = RELEASE


def load_motion_skill(skill_id: str, expected_hash: str, format: str) -> str:
    """Load only a registered version whose format and exact bytes match its snapshot."""
    skill = _SKILLS.get(skill_id)
    if skill is None or skill != (format, expected_hash):
        raise AuthError("MOTION_SKILL_CHANGED", 409)
    try:
        sources = _STORY_SOURCES if skill_id == _STORY_HTML else (skill_id,)
        source = b"\n".join(read_skill(_ASSETS, name) for name in sources)
        if hashlib.sha256(source).hexdigest() != expected_hash:
            raise ValueError
        return source.decode("utf-8")
    except (OSError, ValueError, UnicodeDecodeError) as exc:
        raise AuthError("MOTION_SKILL_CHANGED", 409) from exc


def resolve_motion_skill(format: str) -> tuple[str, str, str]:
    """Resolve a format to its version, digest and verified instructions."""
    skill_id = _FORMATS.get(format)
    if skill_id is None:
        raise AuthError("MOTION_SKILL_FORMAT_INVALID", 409)
    digest = _SKILLS[skill_id][1]
    return skill_id, digest, load_motion_skill(skill_id, digest, format)


def resolve_html_motion_skill(format: str, *, photo: bool = False) -> tuple[str, str, str]:
    """Resolve the version used by new HTML Reel captures, not legacy directions."""
    if format == "carousel_motion" and photo:
        return resolve_motion_skill(format)
    if format == "story_video" and not photo:
        digest = _SKILLS[_STORY_HTML][1]
        return _STORY_HTML, digest, load_motion_skill(_STORY_HTML, digest, format)
    if format != "reel":
        raise AuthError("MOTION_SKILL_FORMAT_INVALID", 409)
    skill_id = CURRENT["html_reel_photo" if photo else "html_reel_video"]
    digest = _SKILLS[skill_id][1]
    return skill_id, digest, load_motion_skill(skill_id, digest, "reel")
