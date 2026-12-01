"""D2 varies the hook without selecting promo or changing brand identity."""

import pytest

from app.services.motion_archetypes import resolve_archetype
from app.services.motion_gallery import capture_brief, validate_brief
from app.tests.unit.test_motion_gallery import context


@pytest.mark.parametrize(
    "text,expected",
    [
        ("pausa", "soft-pause"),
        ("preparo do café", "warm-ritual"),
        ("descubra um segredo", "soft-curiosity"),
        ("3 motivos!", "soft-pause"),
    ],
)
def test_archetype_selection_and_no_consecutive_repeat(text, expected):
    assert resolve_archetype(text, None)["hook_archetype"] == expected
    assert resolve_archetype(text, expected)["hook_archetype"] != expected


def test_spine_and_freshness_remain_inside_calm_identity_and_freeze():
    ctx = context()
    second = capture_brief(ctx, "second", "date", previous_archetype="soft-pause")
    assert second["creative_brief"]["envelope"]["hook_archetype"] == "warm-ritual"
    assert second["creative_brief"]["envelope"]["identity_id"] == ctx["creative_brief"]["envelope"]["identity_id"]
    assert second["creative_brief"]["palette"] == ctx["creative_brief"]["palette"]
    assert second["creative_brief"]["retention_spine"]["rehook_window"] == [0.4, 0.6]
    validate_brief({**ctx, **second})
    assert capture_brief({}, "later", "later", {**ctx, **second}) == second
