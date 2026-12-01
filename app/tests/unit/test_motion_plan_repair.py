"""Local plan repairs before implement; no provider calls."""

from copy import deepcopy
from unittest.mock import AsyncMock
from uuid import uuid4

import pytest

from app.schemas.motion_audiovisual import MotionAudiovisualDesign, MotionPlannedSound
from app.schemas.motion_production import HTMLMotionComposition
from app.services.auth import AuthError
from app.services.motion_editorial_sound import SOUND_CONTRACT, verify_editorial_sound
from app.services.motion_plan_repair import (
    PLAN_REPAIR_CONTRACT,
    classify,
    repair_construction_plan,
    repair_enabled,
)
from app.tests.unit.test_motion_progression import progressive


def test_plan_repair_event_kinds_match_lab_check():
    import re

    allowed = re.compile(
        r"^(draft|attachment|collection|run|effect|checkpoint|artifact|feedback|trace)\.[a-z_]{1,48}$"
    )
    for kind in ("effect.plan_repaired", "effect.plan_replanned", "effect.plan_repair_failed"):
        assert allowed.match(kind)
    for kind in ("plan.repaired", "plan.replanned", "plan.repair_failed"):
        assert not allowed.match(kind)


def _sha() -> str:
    return "a" * 64


def _sound(*, offset_ms: int, candidate_id: str = "cup-contact") -> MotionPlannedSound:
    return MotionPlannedSound.model_validate(
        dict(
            candidate_id=candidate_id,
            candidate_sha256=_sha(),
            scene_id="s0",
            element_id="s0-video",
            action_start_ms=offset_ms,
            action_end_ms=offset_ms + 200,
            purpose="Acentuar ação sintética",
            listening_checks=["suitability", "source_duplication", "voice_intelligibility"],
            trim_start_ms=0,
            trim_end_ms=200,
            offset_ms=offset_ms,
            volume=0.1,
            fade_in_ms=10,
            fade_out_ms=30,
        )
    )


def _design(*sounds: MotionPlannedSound) -> MotionAudiovisualDesign:
    return MotionAudiovisualDesign.model_validate(
        dict(
            interpretation="Sintético",
            functions=[],
            sounds=[s.model_dump(mode="json") for s in sounds],
            omitted_sounds=[],
            limitations=["Sem escuta"],
        )
    )


def _ctx_plan():
    ctx, data = progressive()
    ctx = {
        **ctx,
        "editorial_sound_contract": deepcopy(SOUND_CONTRACT),
        "plan_repair_contract": deepcopy(PLAN_REPAIR_CONTRACT),
        "sound_library": {
            "items": [dict(id="cup-contact", license="CC0-1.0"), dict(id="coffee-pour", license="CC0-1.0")]
        },
    }
    return ctx, HTMLMotionComposition.model_validate(data)


def test_classify_and_contract():
    assert classify("MOTION_EDITORIAL_SOUND_ACTION_REQUIRED") == "local"
    assert classify("MOTION_SCENE_ANCHOR_UNVERIFIED") == "local"
    assert classify("MOTION_VIDEO_STATE_PROGRESSION_REQUIRED") == "local"
    assert classify("MOTION_EDITORIAL_SOUND_INVALID") == "fail_closed"
    assert classify("MOTION_VIDEO_DESIGN_REQUIRED") == "ai_replan"
    assert repair_enabled({"plan_repair_contract": PLAN_REPAIR_CONTRACT})
    assert not repair_enabled({})


def test_local_repair_completes_scene_states():
    from app.services.motion_progression import validate_progression

    ctx, data = progressive()
    data["motion_plan"]["scenes"][0]["scene_record"]["concept"]["states"].pop()
    bad = HTMLMotionComposition.model_validate(data)
    with pytest.raises(AuthError, match="STATE_PROGRESSION_REQUIRED"):
        validate_progression(bad, ctx)
    repaired, receipt = repair_construction_plan(bad, ctx, "MOTION_VIDEO_STATE_PROGRESSION_REQUIRED")
    assert repaired is not None and receipt.kind == "local"
    assert len(repaired.motion_plan.scenes[0].scene_record.concept.states) >= 2
    validate_progression(repaired, ctx)


def test_local_repair_clears_unverified_anchors():
    from app.services.motion_editorial import verify_editorial
    from app.tests.unit.test_motion_editorial import ASSETS, example

    ctx, data = example()
    ctx = {**ctx, "plan_repair_contract": deepcopy(PLAN_REPAIR_CONTRACT)}
    data["motion_plan"]["scenes"][0]["scene_record"]["source"]["anchors"] = [
        dict(kind="word", text="invented", t_ms=0, confidence="verified")
    ]
    data["motion_plan"]["scenes"][0]["scene_record"]["source"]["phrase"] = "invented"
    bad = HTMLMotionComposition.model_validate(data)
    with pytest.raises(AuthError, match="ANCHOR_UNVERIFIED"):
        verify_editorial(bad, ctx, ASSETS)
    repaired, receipt = repair_construction_plan(bad, ctx, "MOTION_SCENE_ANCHOR_UNVERIFIED")
    assert repaired is not None and receipt.kind == "local"
    assert repaired.motion_plan.scenes[0].scene_record.source.anchors == ()
    assert repaired.motion_plan.scenes[0].scene_record.source.phrase == ""
    verify_editorial(repaired, ctx, ASSETS)


def test_local_repair_clears_all_scenes_anchors_in_one_pass():
    from app.services.motion_editorial import verify_editorial
    from app.tests.unit.test_motion_editorial import ASSETS, example

    ctx, data = example()
    ctx = {**ctx, "plan_repair_contract": deepcopy(PLAN_REPAIR_CONTRACT)}
    for scene in data["motion_plan"]["scenes"]:
        scene["scene_record"]["source"]["phrase"] = "invented span"
        scene["scene_record"]["source"]["anchors"] = [
            dict(kind="word", text="invented", t_ms=0, confidence="estimated")
        ]
    bad = HTMLMotionComposition.model_validate(data)
    with pytest.raises(AuthError, match="ANCHOR_UNVERIFIED"):
        verify_editorial(bad, ctx, ASSETS)
    repaired, receipt = repair_construction_plan(bad, ctx, "MOTION_SCENE_ANCHOR_UNVERIFIED")
    assert repaired is not None and receipt.kind == "local"
    assert all(s.scene_record.source.phrase == "" for s in repaired.motion_plan.scenes)
    assert all(s.scene_record.source.anchors == () for s in repaired.motion_plan.scenes)
    verify_editorial(repaired, ctx, ASSETS)


def test_record_plan_repair_namespaces_do_not_collide():
    from uuid import UUID, uuid5

    run = UUID("bbc46991-6fb5-5c1c-8ca8-2a9dda3af30b")
    assert uuid5(run, "plan-repair:1") != uuid5(run, "plan-repair:storyboard:1")


def test_snap_sfx_to_nearest_action_beat():
    ctx, plan = _ctx_plan()
    bad = plan.model_copy(update={"audiovisual": _design(_sound(offset_ms=6440))})
    with pytest.raises(AuthError, match="ACTION_REQUIRED"):
        verify_editorial_sound(bad, ctx)
    repaired, receipt = repair_construction_plan(bad, ctx, "MOTION_EDITORIAL_SOUND_ACTION_REQUIRED")
    assert repaired is not None and receipt.kind == "local"
    assert repaired.audiovisual.sounds[0].offset_ms == 6000
    verify_editorial_sound(repaired, ctx)


def test_sound_action_invalid_clips_window_to_beat():
    """Café: snap offset alone left action_end past enter → SOUND_ACTION_INVALID."""
    from app.schemas.motion_audiovisual import MotionSoundOmission
    from app.services.motion_sound_library import validate_sound_design

    ctx, plan = _ctx_plan()
    element = next(e for e in plan.motion_plan.scenes[0].elements if e.role != "text")
    enter = next(b for b in element.beats if b.phase == "enter")
    sound = _sound(offset_ms=enter.start_ms).model_copy(
        update={
            "scene_id": plan.motion_plan.scenes[0].id,
            "element_id": element.id,
            "action_start_ms": enter.start_ms,
            "action_end_ms": enter.start_ms + 5000,
            "trim_end_ms": 200,
        }
    )
    design = _design(sound).model_copy(
        update={"omitted_sounds": (MotionSoundOmission(candidate_id="coffee-pour", reason="não usado"),)}
    )
    bad = plan.model_copy(update={"audiovisual": design})
    ctx = {
        **ctx,
        "request": {**ctx.get("request", {}), "propose_direction": True},
        "sound_library": {
            "items": [
                dict(id="cup-contact", license="CC0-1.0", sha256=_sha(), duration_ms=500),
                dict(id="coffee-pour", license="CC0-1.0", sha256=_sha(), duration_ms=500),
            ]
        },
    }
    with pytest.raises(AuthError, match="SOUND_ACTION_INVALID"):
        validate_sound_design(bad, ctx)
    repaired, receipt = repair_construction_plan(bad, ctx, "MOTION_SOUND_ACTION_INVALID")
    assert repaired is not None and receipt.kind == "local"
    fixed = repaired.audiovisual.sounds[0]
    assert fixed.action_end_ms <= enter.end_ms
    assert fixed.action_start_ms == enter.start_ms
    validate_sound_design(repaired, ctx)


def test_omit_sfx_when_no_nearby_beat():
    ctx, plan = _ctx_plan()
    # Only early beats; offset far beyond 1500ms window from last enter (~9000+).
    bad = plan.model_copy(update={"audiovisual": _design(_sound(offset_ms=59000))})
    repaired, receipt = repair_construction_plan(bad, ctx, "MOTION_EDITORIAL_SOUND_ACTION_REQUIRED")
    assert repaired is not None and receipt.after == "omitted"
    assert repaired.audiovisual.sounds == ()
    assert repaired.audiovisual.omitted_sounds[0].candidate_id == "cup-contact"
    verify_editorial_sound(repaired, ctx)


def test_omit_unpinned_sfx():
    ctx, plan = _ctx_plan()
    bad = plan.model_copy(update={"audiovisual": _design(_sound(offset_ms=0, candidate_id="not-pinned"))})
    repaired, receipt = repair_construction_plan(bad, ctx, "MOTION_EDITORIAL_SOUND_PIN_REQUIRED")
    assert repaired is not None and receipt.kind == "local"
    assert repaired.audiovisual.sounds == ()
    verify_editorial_sound(repaired, ctx)


def test_edl_cosmetic_bumps_crop():
    ctx, plan = _ctx_plan()
    scenes = list(plan.motion_plan.scenes)
    for i, scene in enumerate(scenes):
        edit = scene.video_layout.edit
        crop = edit.crop_from.model_copy(update={"scale": 1.0})
        new_edit = edit.model_copy(update={"crop_from": crop, "crop_to": crop})
        scenes[i] = scene.model_copy(
            update={"video_layout": scene.video_layout.model_copy(update={"edit": new_edit})}
        )
    bad = plan.model_copy(update={"motion_plan": plan.motion_plan.model_copy(update={"scenes": tuple(scenes)})})
    with pytest.raises(AuthError, match="COSMETIC"):
        verify_editorial_sound(bad, ctx)
    repaired, receipt = repair_construction_plan(bad, ctx, "MOTION_EDITORIAL_EDL_COSMETIC")
    assert repaired is not None and receipt.kind == "local"
    assert repaired.motion_plan.scenes[0].video_layout.edit.crop_to.scale == 1.04
    verify_editorial_sound(repaired, ctx)


async def test_accept_applies_local_repair_without_provider_replan(monkeypatch):
    from app.adapters.motion_inputs import PreparedMotionInput
    from app.services import motion_construction
    from app.services.motion_construction import accept_construction_plan

    ctx, plan = _ctx_plan()
    bad = plan.model_copy(update={"audiovisual": _design(_sound(offset_ms=6440))})
    prepared = PreparedMotionInput(
        context={
            "editorial_sound_contract": ctx["editorial_sound_contract"],
            "plan_repair_contract": ctx["plan_repair_contract"],
            "sound_library": ctx["sound_library"],
        },
        assets=(),
        audio=bad.audio.model_dump(mode="json"),
        duration_ms=plan.motion_plan.duration_ms,
        source_frames=(),
    )

    def gates(artifact, context, *, duration_ms, asset_ids):
        verify_editorial_sound(artifact, context)

    monkeypatch.setattr(motion_construction, "validate_declarations", lambda *a, **k: None)
    monkeypatch.setattr(motion_construction, "require_staging_materials", lambda *a, **k: None)
    monkeypatch.setattr(motion_construction, "validate_construction_gates", gates)
    effects = AsyncMock()
    effects.claim = AsyncMock()
    effects.received = AsyncMock()
    effects.capacity = AsyncMock(return_value=True)
    effects.model = AsyncMock()
    effects.execution = None
    effects.run = None
    effects.requests.settings.motion_ai_reservation_usd_micros = 1
    out = await accept_construction_plan(
        effects, object(), {"operation_id": uuid4(), "actor_id": uuid4()}, uuid4(), prepared, bad
    )
    assert out.audiovisual.sounds[0].offset_ms == 6000
    effects.model.assert_not_awaited()
    effects.claim.assert_awaited()
    assert effects.claim.await_args.args[4]["event_kind"] == "effect.plan_repaired"


async def test_plan_motion_defers_sound_gates_to_accept(monkeypatch):
    """Regression: SOUND_ACTION must not fail-closed inside plan_motion before repair."""
    from app.adapters.motion_inputs import PreparedMotionInput
    from app.services import motion_construction
    from app.services.motion_construction import plan_motion
    from app.services.motion_protocols import MotionModelResult

    ctx, plan = _ctx_plan()
    bad = plan.model_copy(update={"audiovisual": _design(_sound(offset_ms=6440))})
    prepared = PreparedMotionInput(
        context=ctx,
        assets=(),
        audio=bad.audio.model_dump(mode="json"),
        duration_ms=plan.motion_plan.duration_ms,
        source_frames=(),
    )
    effects = AsyncMock()
    effects.capacity = AsyncMock(return_value=True)
    effects.model = AsyncMock(
        return_value=MotionModelResult(
            composition=None,
            review=None,
            provider_request_id="x",
            usage={},
            estimated_usd_micros=1,
            raw_response=b"{}",
            http_status=200,
            construction_plan=bad,
        )
    )
    effects.requests.settings.motion_ai_reservation_usd_micros = 1
    monkeypatch.setattr(motion_construction, "staged_generation_enabled", lambda _ctx: True)
    monkeypatch.setattr("app.services.motion_preflight.run_preflight", lambda *a, **k: None)
    monkeypatch.setattr(motion_construction, "require_quality_readiness", lambda *a, **k: None)
    called = {"declarations": 0}

    def boom(*_a, **_k):
        called["declarations"] += 1
        raise AuthError("MOTION_EDITORIAL_SOUND_ACTION_REQUIRED", 409)

    monkeypatch.setattr(motion_construction, "validate_declarations", boom)
    out = await plan_motion(
        effects, object(), {"operation_id": uuid4(), "max_corrections": 1}, uuid4(), prepared
    )
    assert out is bad
    assert called["declarations"] == 0


def test_replan_feedback_teaches_kinetic_gap_without_local_mutation():
    from app.services.motion_plan_repair import PlanRepairReceipt, classify, replan_feedback

    assert classify("MOTION_VIDEO_KINETIC_TEXT_REQUIRED") == "ai_replan"
    receipt = PlanRepairReceipt(
        code="MOTION_VIDEO_KINETIC_TEXT_REQUIRED",
        kind="ai_replan",
        title="Cinética",
        cause="hold fantasma",
        fix="replan",
        path="beats",
        before=None,
        after=None,
    )
    text = replan_feedback([receipt])
    assert "Gap #1 cinética" in text
    assert "hold fantasma" in text or "opacity 0" in text


async def test_storyboard_accept_replans_once_then_reimplements(monkeypatch):
    from types import SimpleNamespace

    from app.adapters.motion_inputs import PreparedMotionInput
    from app.services.motion_protocols import MotionModelResult
    from app.services.motion_storyboards import MotionStoryboards

    ctx, composition = _ctx_plan()
    fixed = composition.model_copy(update={"html": "<main data-fixed/>"})
    prepared = PreparedMotionInput(
        context=ctx,
        assets=(),
        audio=composition.audio.model_dump(mode="json"),
        duration_ms=composition.motion_plan.duration_ms,
        source_frames=(),
    )
    effects = AsyncMock()
    effects.claim = AsyncMock()
    effects.received = AsyncMock()
    effects.capacity = AsyncMock(return_value=True)
    effects.model = AsyncMock(
        return_value=MotionModelResult(
            composition=None,
            review=None,
            provider_request_id="replan",
            usage={},
            estimated_usd_micros=1,
            raw_response=b"{}",
            http_status=200,
            construction_plan=composition,
        )
    )
    effects.execution = None
    effects.run = None
    effects.requests.settings.motion_ai_reservation_usd_micros = 1
    calls = {"n": 0}
    implement_kwargs: dict = {}

    def gates(artifact, context, *, duration_ms, asset_ids):
        calls["n"] += 1
        if calls["n"] == 1:
            raise AuthError("MOTION_VIDEO_KINETIC_TEXT_REQUIRED", 409)

    async def fake_implement(_effects, _provider, _row, _token, working, accepted, _illustrations, **kwargs):
        assert accepted is composition
        implement_kwargs.update(kwargs)
        return working, fixed

    monkeypatch.setattr("app.services.motion_storyboards.validate_motion_plan", gates)
    monkeypatch.setattr("app.services.motion_construction.generate_implementation", fake_implement)
    monkeypatch.setattr("app.services.motion_construction.validate_declarations", lambda *a, **k: None)
    monkeypatch.setattr("app.services.motion_construction.validate_construction_gates", lambda *a, **kw: None)
    boards = MotionStoryboards(SimpleNamespace(context=object()), SimpleNamespace())
    _working, out = await boards._accept_composition(
        {"operation_id": uuid4(), "actor_id": uuid4()},
        uuid4(),
        prepared,
        composition,
        effects,
        provider=object(),
        illustrations=None,
    )
    assert out is fixed
    assert calls["n"] == 2
    assert implement_kwargs.get("calls") == 1
    effects.model.assert_awaited_once()
    job = effects.model.await_args.args[3]
    assert "Gap #1 cinética" in job.context["plan_repair_feedback"]
    kinds = [c.args[4]["event_kind"] for c in effects.claim.await_args_list]
    assert "effect.plan_replanned" in kinds
    # Preflight: replan + redo (2× reserve) before paying for replan.
    assert any(c.args[-1] == 2 for c in effects.capacity.await_args_list)


def test_static_crop_without_zoom_is_centered_before_implementation():
    from app.schemas.motion_production import MotionConstructionPlan

    ctx, composition = _ctx_plan()
    plan = MotionConstructionPlan.model_construct(motion_plan=composition.motion_plan)
    scenes = list(plan.motion_plan.scenes)
    scene = scenes[0]
    edit = scene.video_layout.edit
    crop = edit.crop_from.model_copy(update={"scale": 1, "x": 0.03, "y": -0.04})
    edit = edit.model_copy(update={"crop_from": crop, "crop_to": crop})
    layout = scene.video_layout.model_copy(update={"edit": edit})
    scenes[0] = scene.model_copy(update={"video_layout": layout})
    plan = plan.model_copy(update={"motion_plan": plan.motion_plan.model_copy(update={"scenes": tuple(scenes)})})
    fixed, receipt = repair_construction_plan(plan, ctx, "MOTION_VIDEO_CROP_UNSAFE")
    corrected = fixed.motion_plan.scenes[0].video_layout.edit
    assert corrected.crop_from == corrected.crop_to == crop.model_copy(update={"x": 0, "y": 0})
    assert fixed.motion_plan.scenes[0].video_layout.design == layout.design
    assert scenes[0].video_layout.edit.crop_from == crop
    assert receipt.kind == "local" and scene.id in receipt.before
    again, _ = repair_construction_plan(fixed, ctx, "MOTION_VIDEO_CROP_UNSAFE")
    assert again is None


async def test_replanned_static_crop_reenters_local_repair_before_implementation(monkeypatch):
    from types import SimpleNamespace

    from app.adapters.motion_inputs import PreparedMotionInput
    from app.schemas.motion_production import MotionConstructionPlan
    from app.services import motion_construction as construction

    ctx, composition = _ctx_plan()
    initial = MotionConstructionPlan.model_construct(motion_plan=composition.motion_plan, audio=composition.audio)
    scenes = list(initial.motion_plan.scenes)
    scene = scenes[-1]
    layout = scene.video_layout
    crop = layout.edit.crop_from.model_copy(update={"scale": 1.0, "x": 0.0, "y": -0.015})
    edit = layout.edit.model_copy(update={"crop_from": crop, "crop_to": crop})
    scenes[-1] = scene.model_copy(update={"video_layout": layout.model_copy(update={"edit": edit})})
    revised = initial.model_copy(
        update={"motion_plan": initial.motion_plan.model_copy(update={"scenes": tuple(scenes)})}
    )
    prepared = PreparedMotionInput(
        context=ctx,
        assets=(),
        source_frames=(),
        audio=initial.audio.model_dump(mode="json"),
        duration_ms=initial.motion_plan.duration_ms,
    )

    def validate(plan, _prepared):
        if plan is initial:
            raise AuthError("MOTION_VIDEO_KINETIC_TEXT_REQUIRED", 409)
        if plan.motion_plan.scenes[-1].video_layout.edit.crop_from.y:
            raise AuthError("MOTION_VIDEO_CROP_UNSAFE", 409)

    monkeypatch.setattr(construction, "validate_declarations", validate)
    monkeypatch.setattr(construction, "validate_construction_gates", lambda *args, **kwargs: None)
    effects = AsyncMock()
    effects.requests.settings.motion_ai_reservation_usd_micros = 1
    effects.capacity.return_value = True
    effects.execution = None
    effects.model.return_value = SimpleNamespace(construction_plan=revised, composition=None)
    out = await construction.accept_construction_plan(
        effects, object(), {"operation_id": uuid4(), "actor_id": uuid4()}, uuid4(), prepared, initial
    )
    assert out.motion_plan.scenes[-1].video_layout.edit.crop_from.y == 0
    assert out.motion_plan.scenes[-1].video_layout.edit.crop_to.y == 0
    effects.model.assert_awaited_once()
    assert [c.args[4]["event_kind"] for c in effects.claim.await_args_list] == [
        "effect.plan_replanned",
        "effect.plan_repaired",
    ]
