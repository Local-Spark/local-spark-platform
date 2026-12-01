from types import SimpleNamespace as Obj
from unittest.mock import AsyncMock

import pytest

from app.services.auth import AuthError
from app.services.motion_construction import implement_prepared_plan
from app.services.motion_plan_repair import repair_construction_plan
from app.services.motion_planned_type import ERROR, type_issues


def sample(copy="Pour-over", appearance="DejaVu Serif 36px, #FFFFFF"):
    context = {
        "video_reel_contract": {"version": "motion-video-reel-v4"},
        "creative_gallery_contract": {"version": "motion-creative-gallery-v1"},
        "creative_brief": {"motion_reference": {"id": "sample"}, "palette": {"roles": {"bg": "#FFF8EC"}}},
        "visual_progression_contract": {"version": "motion-progression-v3"},
        "output": {"width": 720},
    }
    scene = Obj(
        id="offer",
        elements=[Obj(id="plate", role="graphic", related_element_ids=("title",))],
        video_layout=Obj(design=Obj(layers=[Obj(element_id="plate", shape="rectangle", box=Obj(width=0.28))])),
        scene_record=Obj(concept=Obj(text=[Obj(element_id="title", string=copy)])),
    )
    direction = Obj(scene_id="offer", elements=[Obj(element_id="title", appearance=appearance)])
    return Obj(motion_plan=Obj(scenes=[scene]), scene_direction=Obj(scenes=[direction])), context


@pytest.mark.parametrize(
    "appearance", ["DejaVu Serif36px, #FFFFFF", "DejaVu Serif 36px, glifos #FFFFFF sobre fundo #3B3028"]
)
def test_hyphenated_offer_fits_its_plate(appearance):
    plan, context = sample(appearance=appearance)
    assert type_issues(plan, context) == []


def test_gauntlet_feedback_names_each_contradiction():
    plan, context = sample("Menu especial", "DejaVu Serif 44px, glifos #FFF8EC")
    _, receipt = repair_construction_plan(plan, context, ERROR)
    assert len(receipt.before) == 3
    assert all("offer/title" in issue for issue in receipt.before)
    assert "201.6px" in receipt.cause
    assert receipt.kind == "ai_replan"


def test_unmeasurable_or_unpinned_direction_is_left_for_visual_review():
    plan, context = sample("Two words", "Fundo #123456")
    context.pop("visual_progression_contract")
    assert type_issues(plan, context) == []
    context.pop("creative_gallery_contract")
    assert type_issues(plan, context) == []


async def test_paid_implementation_never_receives_invalid_plan():
    plan, context = sample(appearance="DejaVu Serif 44px, #FFF8EC")
    effects = AsyncMock()
    with pytest.raises(AuthError, match=ERROR):
        await implement_prepared_plan(effects, None, {}, None, Obj(context=context), plan)
    effects.model.assert_not_awaited()


@pytest.mark.parametrize("color,valid", [("#FFF8EC", True), ("#233441", True), ("#CC0000", False)])
def test_phrase_uses_current_kit(color, valid):
    plan, context = sample("Uma pausa", f"DejaVu Serif 32px, glifos {color}")
    context["video_reel_contract"]["version"] = "motion-video-reel-v5"
    context["creative_brief"]["palette"]["roles"]["ink"] = "#233441"
    assert (type_issues(plan, context) == []) is valid
