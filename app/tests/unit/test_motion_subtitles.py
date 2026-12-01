import pytest

from app.schemas.motion_production import HTMLMotionComposition
from app.services.auth import AuthError
from app.services.motion_subtitles import (
    SUBTITLE_CONTRACT,
    kinetic_caption_windows,
    validate_subtitles,
)
from app.tests.unit.test_motion_progression import progressive


def test_suppress_required_when_overlap_kinetic_caption():
    ctx, data = progressive()
    beat = data["motion_plan"]["scenes"][0]["elements"][0]["beats"][0]
    data["motion_plan"]["scenes"][0]["elements"].append(
        dict(
            id="s0-text",
            role="text",
            asset_id=None,
            purpose="Caption",
            related_element_ids=[],
            coordination="Synthetic",
            beats=[dict(beat, phase="hold")],
        )
    )
    ctx = {**ctx, "subtitle_contract": SUBTITLE_CONTRACT, "subtitle_tracks": [{"start_ms": 0, "end_ms": 500}]}
    comp = HTMLMotionComposition.model_validate(data)
    assert kinetic_caption_windows(comp)
    with pytest.raises(AuthError, match="SUPPRESS_REQUIRED"):
        validate_subtitles(comp, ctx)
    ctx["subtitle_tracks"][0]["suppress"] = True
    validate_subtitles(comp, ctx)
    validate_subtitles(comp, {})
