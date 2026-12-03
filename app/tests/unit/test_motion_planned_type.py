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


@pytest.mark.parametrize("top,invalid", [(922, True), (850, False)])
def test_planned_two_line_invitation_respects_readable_area(top, invalid):
    plan, context = sample("Vem tomar um café", "DejaVu Serif 54 px, duas linhas")
    context["video_reel_contract"]["version"] = "motion-video-reel-v5"
    context["output"]["height"] = 1280
    scene = plan.motion_plan.scenes[0]
    scene.video_layout.cta_element_id = "title"
    scene.elements.append(Obj(id="title", role="text", coordination=f"x=76 px, y={top} px"))
    issues = type_issues(plan, context)
    assert any("área de leitura" in issue for issue in issues) is invalid


def test_scoped_reflow_preserves_copy_and_geometry():
    from copy import deepcopy
    from unittest.mock import patch

    from app.services.creation_lab_qualified_revision import reflow_reviewed_text

    plan, context = sample()
    context["output"]["height"] = 1280
    scene = plan.motion_plan.scenes[0]
    scene.elements.append(Obj(id="title", role="text"))
    element = {
        "id": "title",
        "role": "text",
        "coordination": "x=76 px, y=922 px, largura máxima 560 px. Duas linhas",
        "beats": [{"start_state": '{"y":16}', "end_state": '{"y":0}'}],
    }
    direction = {"element_id": "title", "appearance": "DejaVu Serif 54 px, duas linhas"}
    item = {"element_id": "title", "string": "Um convite"}
    doc = {
        "motion_plan": {
            "scenes": [{"id": "end", "elements": [element], "scene_record": {"concept": {"text": [item]}}}]
        },
        "scene_direction": {"scenes": [{"scene_id": "end", "elements": [direction]}]},
    }
    from unittest.mock import Mock

    original = Mock(html="<head></head>", motion_plan=plan.motion_plan)
    original.model_dump.side_effect = lambda **kw: deepcopy(doc)
    original.model_copy.side_effect = lambda update: Obj(**update)
    context["creative_brief"]["palette"]["roles"]["ink"] = "#342211"
    with patch(
        "app.services.creation_lab_qualified_revision.HTMLMotionComposition.model_validate", side_effect=lambda x: x
    ):
        result = reflow_reviewed_text(original, context, "title")
        assert "white-space:nowrap" in result["html"] and "top:922px" in result["html"]
        assert result["motion_plan"]["scenes"][0]["scene_record"]["concept"]["text"] == [item]
        assert result["scene_direction"]["scenes"][0]["elements"][0]["appearance"].endswith("uma linha")
        item["string"] *= 15
        with pytest.raises(AuthError, match="MOTION_OVERLAY_ADJUSTMENT_INVALID"):
            reflow_reviewed_text(original, context, "title")
