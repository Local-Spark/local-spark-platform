from types import SimpleNamespace

import pytest

from app.adapters.material_media import MaterialError
from app.adapters.motion_reference import measure_movement
from app.schemas.motion_production import MotionConstructionPlan
from app.services.motion_composition_cards import composition_cards
from app.services.motion_context import digest
from app.services.motion_gallery import capture_brief, reference_media
from app.services.motion_storyboard_frames import storyboard_moments
from app.services.motion_temporal import POLICY_V3
from app.services.motion_video_audio import DUCK, speech_mix
from app.tests.unit.test_motion_gallery import composition, context
from app.tests.unit.test_motion_storyboards import boarded


def test_reference_is_bound_to_real_media_and_early_cards():
    ctx = context()
    ctx["request"]["instruction"] = "Reel com energia de promoção"
    ctx.update(capture_brief(ctx, "run", "now"))
    ref = ctx["creative_brief"]["motion_reference"]
    assert ref["slug"] == "showreel"
    assert reference_media(ref).startswith(b"\xff\xd8")
    assert reference_media(ref, video=True)[4:8] == b"ftyp"
    assert digest(ctx["creative_brief"]) == ctx["creative_brief_sha256"]
    artifact = composition(ctx)
    packet = artifact.model_dump(mode="json", exclude={"html", "scene_init"})
    packet.update(illustrations=[], scene_direction=boarded().scene_direction)
    plan = MotionConstructionPlan.model_validate(packet)
    cards = composition_cards(plan, SimpleNamespace(context=ctx, asset_previews=(), source_frames=()))
    assert [c["scene_id"] for c in cards] == [scene.id for scene in plan.motion_plan.scenes]
    assert all(card["jpeg"] and card["copy"] for card in cards)


def test_storyboard_preserves_event_samples_and_marks_cards():
    item = boarded()
    ctx = {"creative_contract": {"temporal_review": POLICY_V3}}
    old = storyboard_moments(item, ctx)
    new = storyboard_moments(item, {**ctx, "creative_brief": {"motion_reference": {"slug": "showreel"}}})
    assert {(m["frame_index"], m["event_id"]) for m in old if "event_id" in m} <= {
        (m["frame_index"], m["event_id"]) for m in new if "event_id" in m
    }
    assert len([m for m in new if m.get("composition_card")]) == len(item.motion_plan.scenes)


def test_bed_tracks_follow_source_cues_after_edit_and_preserve_legacy():
    original = dict(role="original", trim_start_ms=8000, trim_end_ms=12000, offset_ms=0)
    music = dict(role="music", trim_start_ms=0, trim_end_ms=4000, offset_ms=0, volume=0.2, fade_in_ms=0, fade_out_ms=0)
    tracks = [original, music]
    assert speech_mix(tracks, {}) == (tracks, DUCK)
    ctx = {"creative_brief": {"motion_reference": {"slug": "showreel"}}}
    assert speech_mix(tracks, ctx) == (tracks, DUCK)
    ctx["transcript"] = {"provenance": "local_asr_unreviewed", "cues": [{"start_ms": 9000, "end_ms": 10000}]}
    for crowded in ([original, music, music], [original, music] + [{"role": "effect"}] * 14):
        assert speech_mix(crowded, ctx) == (crowded, DUCK)
    mixed, duck = speech_mix(tracks, ctx)
    assert duck is None and mixed[0] == original
    assert mixed[1]["volume"] == pytest.approx(music["volume"] * 0.25)
    assert all(t["volume"] + mixed[1]["volume"] == pytest.approx(music["volume"]) for t in mixed[2:])
    assert sorted((t["offset_ms"], t["trim_end_ms"]) for t in mixed[2:]) == [(0, 900), (2140, 4000)]
    assert all(t["fade_in_ms"] and t["fade_out_ms"] for t in mixed[2:])


async def test_measure_only_verified_media():
    with pytest.raises(MaterialError, match="MOTION_REFERENCE_INPUT_CHANGED"):
        await measure_movement(b"invalid", "wrong")
