"""Regression tests for creative intent, verified sources and pre-approval visual gate."""

from types import SimpleNamespace
from unittest.mock import AsyncMock
from uuid import uuid4

import pytest

from app.schemas.motion_production import MotionReview
from app.services.auth import AuthError
from app.services.motion_code_styles import style_sources
from app.services.motion_direction_loop import DIRECTION_LOOP_SIZES
from app.services.motion_gallery import PROMO, capture_brief, resolve_brief
from app.services.motion_protocols import MotionModelResult
from app.services.motion_storyboard_review import review_storyboard
from app.tests.unit.test_motion_ai import composition, frame, review_data
from app.tests.unit.test_motion_gallery import context


def test_promo_intensity_keeps_light_music_independent_and_freezes():
    ctx = context()
    ctx["request"]["instruction"] = "Reel bem animado, ritmo mais rápido, energia de promoção. Música leve por baixo."
    fresh = capture_brief(ctx, "new", "date")
    envelope = fresh["creative_brief"]["envelope"]
    assert envelope["identity_id"] == PROMO
    assert envelope["motion_intensity"] == "high"
    assert envelope["pacing"] == "rapid-fire"
    assert envelope["hook_archetype"] != "soft-pause"
    assert envelope["music_mood"] == "light-friendly"
    assert envelope["motion_dials"]["enter_ms"] == 180
    assert capture_brief({}, "another", "later", {**ctx, **fresh}) == fresh
    assert resolve_brief(ctx["kit"], "r", "t", instruction="promo discreta")["envelope"]["motion_intensity"] == "med"


def test_source_library_is_executable_and_hash_verified(tmp_path, monkeypatch):
    import shutil

    from app.services import motion_code_styles as module

    manifest = style_sources(implementation=False)
    assert len(manifest["styles"]) == 6
    assert all("scene.html" not in item for item in manifest["styles"])
    source = style_sources(implementation=True)
    assert all("seek" in item["scene.html"] for item in source["styles"])
    assert source["shared_library"]
    shutil.copytree(module.ROOT, tmp_path / "styles")
    monkeypatch.setattr(module, "ROOT", tmp_path / "styles")
    lib = module.ROOT / "lib.js"
    saved = lib.read_bytes()
    lib.write_text("changed")
    with pytest.raises(AuthError, match="STYLE_BYTES_CHANGED"):
        style_sources(implementation=True)
    lib.write_bytes(saved)
    (module.ROOT / "S11" / "scene.html").write_text("changed")
    with pytest.raises(AuthError, match="STYLE_BYTES_CHANGED"):
        style_sources(implementation=True)
    assert DIRECTION_LOOP_SIZES == {"S": 2, "M": 4, "L": 8}


@pytest.mark.parametrize("outcome", ["accepted", "revision", "missing", "uncertain"])
async def test_storyboard_review_uses_real_frames_and_durable_identity(outcome):
    from app.adapters.motion_html_renderer import RenderedMotion
    from app.adapters.motion_inputs import PreparedMotionInput

    data = review_data(revise=outcome == "revision")
    if outcome == "uncertain":
        data["verdict"] = "insufficient_evidence"
    result = MotionModelResult(review=None if outcome == "missing" else MotionReview.model_validate(data))
    effects = SimpleNamespace(model=AsyncMock(return_value=result))
    prepared = PreparedMotionInput({}, (), (), 1000, {})
    rendered = RenderedMotion(b"", "unused", (frame(),), {})
    provider = SimpleNamespace()
    operation = uuid4()
    if outcome in {"missing", "uncertain"}:
        with pytest.raises(AuthError, match="STORYBOARD_REVIEW_"):
            await review_storyboard({}, uuid4(), prepared, composition(), rendered, effects, provider, operation)
    else:
        feedback = await review_storyboard({}, uuid4(), prepared, composition(), rendered, effects, provider, operation)
        assert (feedback is None) == (outcome == "accepted")
    request = effects.model.await_args.args[3]
    assert request.frames == rendered.evidence
    assert request.context["review_stage"] == "storyboard"
    assert request.context["render_diagnostics"]["audio_observed"] is False
    assert request.operation_id != operation


async def test_temporal_matte_is_claimed_before_inference_and_restores_verified_atlases(monkeypatch):
    import base64
    import hashlib
    from dataclasses import replace

    from app.adapters.motion_html_renderer import RenderAsset
    from app.services.motion_person_mask import PERSON_MASK_CONTRACT
    from app.tests.unit.test_motion_person_mask import frame_png, service
    from app.tests.unit.test_motion_video_capabilities import prepared as base_prepared

    mask, row = service()
    mask.effects.requests.settings.motion_person_mask_model_path = "/configured/model.onnx"
    data = b"synthetic recording"
    source = RenderAsset("assets/source.mp4", "video/mp4", data, hashlib.sha256(data).hexdigest())
    prepared = replace(base_prepared({}), assets=(source,), context={"person_mask_contract": PERSON_MASK_CONTRACT})
    sheets = [frame_png(), frame_png((32, 32))]
    timeline = {"fps": 15, "frame_count": 65, "width": 8, "height": 12, "columns": 8, "rows": 8}

    def infer(video, path):
        assert mask.effects.claim.await_count == 1
        assert video == data
        return sheets, timeline

    monkeypatch.setattr("app.adapters.motion_person_matting.video_mattes", infer)
    fresh = await mask.prepare(row, uuid4(), prepared)
    assert len(fresh.assets) == 3
    assert fresh.context["person_mask_timeline"]["sheets"][1] == "assets/person-matte-001.png"
    saved = mask.effects.received.await_args.args[3]
    mask.effects.read_response = AsyncMock(return_value=("received", saved))
    monkeypatch.setattr(
        "app.adapters.motion_person_matting.video_mattes", lambda *args: pytest.fail("restore inferred")
    )
    restored = await mask.prepare(row, uuid4(), prepared, restore=True)
    assert restored == fresh
    saved["sheets"][1]["data"] = base64.b64encode(b"changed").decode()
    with pytest.raises(AuthError, match="BYTES_CHANGED"):
        await mask.prepare(row, uuid4(), prepared, restore=True)


async def test_worker_exposes_only_allowlisted_failure_code():
    from temporalio.exceptions import ApplicationError

    from app.adapters.motion_html_renderer import MotionRenderError
    from app.workflows.creation_lab_activities import CreationLabProductionActivities

    activity = object.__new__(CreationLabProductionActivities)
    for error, expected in [
        (MotionRenderError("MOTION_RENDER_EVIDENCE_LIMIT"), "MOTION_RENDER_EVIDENCE_LIMIT"),
        (AuthError("PRIVATE_CUSTOMER_TEXT", 409), "CREATION_LAB_EXECUTION_FAILED"),
    ]:
        activity.runner = SimpleNamespace(run=AsyncMock(side_effect=error))
        with pytest.raises(ApplicationError, match=expected):
            await activity.run(SimpleNamespace())


async def test_saved_reject_with_grounded_direction_gap_routes_without_repeating_review():
    from app.adapters.motion_html_renderer import RenderedMotion
    from app.adapters.motion_inputs import PreparedMotionInput

    data = review_data(revise=True)
    data["verdict"] = "reject"
    data["issues"][0].update(actionable=False, repair_kind="direction")
    saved = MotionReview.model_validate(data)
    effects = SimpleNamespace(model=AsyncMock())
    prepared = PreparedMotionInput(
        {"direction_loop_contract": {"version": "motion-direction-loop-v2"}}, (), (), 1000, {}
    )
    rendered = RenderedMotion(b"", "unused", (frame(),), {})
    feedback = await review_storyboard(
        {}, uuid4(), prepared, composition(), rendered, effects, SimpleNamespace(), uuid4(), saved_review=saved
    )
    assert feedback["primary_gap"]["repair_kind"] == "direction"
    effects.model.assert_not_awaited()


def test_restored_review_uses_only_the_exact_images_in_the_render_receipt():
    import base64
    import json

    from app.services.creation_lab_motion_resume import reviewed_frames

    f = frame()
    meta = {"version": "current", "at_ms": f.ms, "sha256": f.sha256}
    label = {"type": "input_text", "text": json.dumps(meta)}
    image = {"type": "input_image", "image_url": "data:image/png;base64," + base64.b64encode(f.png).decode()}
    wire = {"input": [{"content": [label, image]}]}
    manifest = [{"ms": f.ms, "sha256": f.sha256}]
    assert reviewed_frames(wire, manifest).evidence[0].png == f.png
    with pytest.raises(AuthError, match="RECAPTURE_EVIDENCE_CHANGED"):
        reviewed_frames(wire, [])
    image["image_url"] = "data:image/png;base64,eA=="
    with pytest.raises(AuthError, match="RECAPTURE_EVIDENCE_CHANGED"):
        reviewed_frames(wire, manifest)
