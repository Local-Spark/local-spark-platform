"""D5/D6 verify a synthetic four-scene editorial timeline before render."""

import pytest

from app.schemas.motion_production import HTMLMotionComposition
from app.services.auth import AuthError
from app.services.motion_editorial import verify_editorial
from app.tests.unit.test_motion_gallery import context

ASSETS = {"assets/source.mp4", "assets/logo.png"}


def example():
    ctx = context()
    scenes, beats = [], []
    for i in range(4):
        start, end = i * 3000, (i + 1) * 3000
        scene_id = f"s{i}"
        elements = [
            dict(
                id=f"{scene_id}-{role}",
                role=role,
                asset_id=asset,
                purpose="Synthetic",
                related_element_ids=[],
                coordination="Synthetic",
                beats=[
                    dict(
                        phase="hold",
                        start_ms=start,
                        end_ms=end,
                        start_state="visible",
                        end_state="visible",
                        trajectory="hold",
                        curve=dict(kind="linear", parameters=[]),
                    )
                ],
            )
            for role, asset in [("video", "assets/source.mp4"), ("image", "assets/logo.png")]
        ]
        crop = dict(scale=1, x=0, y=0)
        record = dict(
            scene_id=scene_id,
            revision=1,
            source=dict(phrase="", in_ms=start, out_ms=end, anchors=[]),
            concept=dict(
                gain="Show ritual",
                format="M01",
                operation="detail",
                entry="cut",
                exit="cut",
                protected_region=None,
                states=[dict(id="a", delta_from_prev=None)],
                text=[dict(string="Pausa suave", hold_s=1)],
            ),
            assets=[
                dict(id=asset, kind="video" if "source" in asset else "image", role="plate") for asset in sorted(ASSETS)
            ],
            checks=dict(
                progression="not_checked", readable="not_checked", occupancy="not_checked", audio="not_applicable"
            ),
        )
        scenes.append(
            dict(
                id=scene_id,
                start_ms=start,
                end_ms=end,
                message="Synthetic scene",
                transition_to_next="cut",
                elements=elements,
                scene_record=record,
                video_layout=dict(
                    mode="cover",
                    video_element_id=f"{scene_id}-video",
                    brand_element_id=f"{scene_id}-image",
                    text_element_ids=[f"{scene_id}-t0", f"{scene_id}-t1"],
                    edit=dict(
                        source_in_ms=start,
                        source_out_ms=end,
                        purpose="detail",
                        transition="cut",
                        intent="Synthetic",
                        crop_from=crop,
                        crop_to=crop,
                    ),
                ),
            )
        )
        beats.append(
            dict(
                scene_id=scene_id,
                t0_ms=start,
                t1_ms=end,
                edit_style=["opening", "source_full", "hero", "phrase"][i],
                format="M01",
                hook_role=["plant", "develop", "rehook", "close"][i],
            )
        )
    data = dict(
        html="<main/>",
        scene_init="window.seek=()=>{}",
        concept="Synthetic",
        source_usage="Synthetic",
        audio=dict(mode="silent", tracks=[]),
        motion_plan=dict(
            version="motion-plan-v1", identity_source="business_kit", duration_ms=12000, scenes=scenes, edit_plan=beats
        ),
    )
    return ctx, data


def test_valid_plan_and_legacy_and_variety_warning():
    ctx, data = example()
    comp = HTMLMotionComposition.model_validate(data)
    assert verify_editorial(comp, ctx, ASSETS) == ()
    assert verify_editorial(comp, {}, ASSETS) == ()
    for beat in data["motion_plan"]["edit_plan"][1:]:
        beat["edit_style"] = "source_full"
    assert verify_editorial(HTMLMotionComposition.model_validate(data), ctx, ASSETS) == ("MOTION_EDIT_VARIETY_LOW",)


def test_balanced_pacing_allows_speech_led_three_scene_average():
    """Café promo ~11.2s / 3 cenas (~3733ms) must clear balanced without engessar cuts."""
    ctx, data = example()
    ctx["creative_brief"]["envelope"]["pacing"] = "balanced"
    plan = data["motion_plan"]
    plan["duration_ms"] = 11200
    plan["scenes"] = plan["scenes"][:3]
    plan["edit_plan"] = plan["edit_plan"][:3]
    windows = ((0, 4500), (4500, 7500), (7500, 11200))
    roles = ("plant", "rehook", "close")
    styles = ("opening", "hero", "phrase")
    for i, ((start, end), role, style) in enumerate(zip(windows, roles, styles, strict=True)):
        scene, beat = plan["scenes"][i], plan["edit_plan"][i]
        scene["start_ms"] = beat["t0_ms"] = start
        scene["end_ms"] = beat["t1_ms"] = end
        beat["hook_role"] = role
        beat["edit_style"] = style
        scene["scene_record"]["source"]["in_ms"] = start
        scene["scene_record"]["source"]["out_ms"] = end
        scene["video_layout"]["edit"]["source_in_ms"] = start
        scene["video_layout"]["edit"]["source_out_ms"] = end
        for element in scene["elements"]:
            element["beats"] = [
                {
                    **element["beats"][0],
                    "start_ms": start,
                    "end_ms": end,
                }
            ]
    assert plan["duration_ms"] / len(plan["edit_plan"]) == pytest.approx(11200 / 3)
    verify_editorial(HTMLMotionComposition.model_validate(data), ctx, ASSETS)


@pytest.mark.parametrize(
    "change,code",
    [
        ("contract", "EDIT_PLAN_INVALID"),
        ("plan", "EDIT_PLAN_INVALID"),
        ("beats", "EDIT_PLAN_INVALID"),
        ("opening", "EDIT_PLAN_INVALID"),
        ("rehook", "RETENTION_SPINE_INVALID"),
        ("close", "RETENTION_SPINE_INVALID"),
        ("gap", "EDIT_PLAN_INVALID"),
        ("M02", "EDIT_PLAN_INVALID"),
        ("layout", "EDIT_FORMAT_INVALID"),
        ("record", "SCENE_RECORD_INVALID"),
        ("region", "PROTECTED_REGION_REQUIRED"),
        ("assets", "SCENE_ASSET_INVALID"),
        ("checks", "CHECKS_UNVERIFIED"),
        ("anchor", "ANCHOR_UNVERIFIED"),
        ("phrase", "ANCHOR_UNVERIFIED"),
        ("hold", "READING_HOLD_INVALID"),
    ],
)
def test_invalid_editorial_is_not_a_creative_approval(change, code):
    ctx, data = example()
    plan = data["motion_plan"]
    scene = plan["scenes"][0]
    record = scene["scene_record"]
    if change == "contract":
        ctx["editorial_process_contract"] = {"version": "unknown"}
    elif change == "plan":
        data["motion_plan"] = None
    elif change == "beats":
        plan["edit_plan"] = None
    elif change == "opening":
        plan["edit_plan"][0]["edit_style"] = "phrase"
    elif change == "rehook":
        plan["edit_plan"][2]["hook_role"] = "develop"
    elif change == "close":
        plan["edit_plan"][-1]["t0_ms"] = 7000
    elif change == "gap":
        plan["edit_plan"][1]["t0_ms"] += 1
    elif change == "M02":
        plan["edit_plan"][0]["format"] = "M02"
    elif change == "layout":
        scene["video_layout"] = None
    elif change == "record":
        scene["scene_record"] = None
    elif change == "region":
        plan["edit_plan"][0]["format"] = record["concept"]["format"] = "M03"
    elif change == "assets":
        record["assets"][0]["id"] = "assets/invented.png"
    elif change == "checks":
        record["checks"]["readable"] = "pass"
    elif change == "anchor":
        record["source"]["anchors"] = [dict(kind="word", text="invented", t_ms=0, confidence="verified")]
    elif change == "phrase":
        record["source"]["phrase"] = "invented"
    else:
        record["concept"]["text"][0]["hold_s"] = 0.3
    with pytest.raises(AuthError, match=code):
        verify_editorial(HTMLMotionComposition.model_validate(data), ctx, ASSETS)


def test_m03_real_anchors_and_no_checks_certification():
    ctx, data = example()
    record = data["motion_plan"]["scenes"][0]["scene_record"]
    data["motion_plan"]["edit_plan"][0]["format"] = record["concept"]["format"] = "M03"
    record["concept"]["protected_region"] = dict(x=0.1, y=0.1, width=0.3, height=0.5)
    record["source"].update(phrase="pausa", anchors=[dict(kind="word", text="pausa", t_ms=100, confidence="estimated")])
    ctx["transcript"] = {"cues": [dict(text="pausa", start_ms=100)]}
    verify_editorial(HTMLMotionComposition.model_validate(data), ctx, ASSETS)
    record["source"]["anchors"][0]["text"] = "invention"
    with pytest.raises(AuthError, match="ANCHOR_UNVERIFIED"):
        verify_editorial(HTMLMotionComposition.model_validate(data), ctx, ASSETS)


def test_multiword_phrase_matches_joined_word_cues():
    """ASR is word-level; scene phrase is a span, not one cue."""
    ctx, data = example()
    record = data["motion_plan"]["scenes"][0]["scene_record"]
    record["source"].update(
        phrase="Feche os olhos",
        anchors=[dict(kind="word", text="Feche", t_ms=0, confidence="estimated")],
    )
    ctx["transcript"] = {
        "cues": [
            dict(text="Feche", start_ms=0),
            dict(text="os", start_ms=380),
            dict(text="olhos", start_ms=540),
        ],
        "text": "Feche os olhos",
    }
    verify_editorial(HTMLMotionComposition.model_validate(data), ctx, ASSETS)
    record["source"]["phrase"] = "frase inventada"
    with pytest.raises(AuthError, match="ANCHOR_UNVERIFIED"):
        verify_editorial(HTMLMotionComposition.model_validate(data), ctx, ASSETS)


def test_compact_wire_carries_gallery_edit_plan_and_records_without_retrofit():
    from app.adapters.motion_ai import _format
    from app.schemas.motion_generation import MotionPlanningOutput

    schema = _format(MotionPlanningOutput, allow_staging=False, allow_gallery=True, allow_editorial=True)["schema"]
    assert {"creative_direction", "creative_brief_sha256", "edit_plan"} <= set(
        schema["$defs"]["CompactMotionPlan"]["properties"]
    )
    assert "scene_record" in schema["$defs"]["CompactMotionScene"]["properties"]
    old = _format(MotionPlanningOutput, allow_staging=False)["schema"]
    assert not {"creative_direction", "creative_brief_sha256", "edit_plan"} & set(
        old["$defs"]["CompactMotionPlan"]["properties"]
    )
    assert "scene_record" not in old["$defs"]["CompactMotionScene"]["properties"]


def test_timeline_end_is_verified_even_for_an_unvalidated_copy():
    ctx, data = example()
    comp = HTMLMotionComposition.model_validate(data)
    plan = comp.motion_plan.model_copy(update={"duration_ms": 12500})
    with pytest.raises(AuthError, match="EDIT_PLAN_INVALID"):
        verify_editorial(comp.model_copy(update={"motion_plan": plan}), ctx, ASSETS)


@pytest.mark.parametrize(
    ("duration", "ok"), [(11200, True), (12000, True), (12001, False), (2000, True), (1999, False)]
)
def test_rapid_pacing_tolerance_on_four_scene_average(duration, ok):
    from app.services.motion_editorial import pacing_in_range

    assert pacing_in_range("rapid-fire", duration, 4) is ok


def test_pacing_outside_guide_reaches_critic_with_timed_evidence_targets():
    from app.services.motion_editorial import editorial_review_context

    ctx, data = example()
    plan = data["motion_plan"]
    plan["duration_ms"] += 4
    plan["scenes"][-1]["end_ms"] += 4
    plan["edit_plan"][-1]["t1_ms"] += 4
    for element in plan["scenes"][-1]["elements"]:
        element["beats"][-1]["end_ms"] += 4
    ctx["creative_brief"]["envelope"]["pacing"] = "rapid-fire"
    piece = HTMLMotionComposition.model_validate(data)
    assert "MOTION_EDIT_PACING_OUTSIDE_GUIDE" in verify_editorial(piece, ctx, ASSETS)
    critic = editorial_review_context(piece, ctx, ASSETS)
    assert critic["pacing_review"]["mean_ms"] == 3001
    assert len(critic["pacing_review"]["scenes"]) == 4
    assert "MOTION_EDIT_PACING_OUTSIDE_GUIDE" in critic["editorial_warnings"]


def test_scene_intent_review_pairs_each_representation_with_its_actual_interval():
    from app.services.motion_editorial import editorial_review_context

    ctx, data = example()
    directions = []
    for scene in reversed(data["motion_plan"]["scenes"]):
        element = scene["elements"][0]["id"]
        directions.append(
            dict(
                scene_id=scene["id"],
                brief_basis="Introduce the offer",
                visual_representation=f"Study for {scene['id']}",
                composition="Side by side",
                narrative_action="Reveal",
                attention_order=[element],
                elements=[
                    dict(element_id=element, depicts="Material", appearance="Wide", construction="authorized_asset")
                ],
            )
        )
    data["scene_direction"] = dict(version="scene-direction-v1", scenes=directions)
    piece = HTMLMotionComposition.model_validate(data)
    ctx["approved_visual_insert"] = {"start_frame": 12, "end_frame": 81, "direction": "Echo the outline"}
    critic = editorial_review_context(piece, ctx, ASSETS)
    insert = critic["approved_insert_review"]
    assert (insert["start_ms"], insert["end_ms"], insert["direction"]) == (400, 2700, "Echo the outline")
    review = critic["scene_intent_review"]
    assert review["scenes"][0]["attention_order"] == [data["motion_plan"]["scenes"][0]["elements"][0]["id"]]
    assert [(s["representation"], s["start_ms"]) for s in review["scenes"]] == [
        (f"Study for s{i}", i * 3000) for i in range(4)
    ]
