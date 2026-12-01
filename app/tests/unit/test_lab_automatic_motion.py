"""New lab snapshots build automatically, including legacy video drafts."""

from unittest.mock import AsyncMock, Mock
from uuid import uuid4

import pytest
from cryptography.fernet import Fernet
from pydantic import SecretStr, ValidationError

from app.schemas.creation_lab import LabStart
from app.schemas.motion_production import MotionRequest
from app.services.creation_lab_motion_requests import LabMotionRequests
from app.services.creation_lab_settings import lab_settings
from app.services.motion_video_requests import planned_video_request


def test_lab_allows_automatic_plan_with_storyboard_only():
    body = planned_video_request(MotionRequest(operation_id=uuid4(), source_asset_id=uuid4(), instruction="Soft"))
    gated = MotionRequest.model_validate({**body.model_dump(mode="json"), "storyboard": True})
    assert gated.automatic_plan and gated.storyboard and not gated.review_checkpoints
    with pytest.raises(ValidationError):
        MotionRequest.model_validate({**body.model_dump(mode="json"), "storyboard": True, "review_checkpoints": True})


def test_lab_settings_enable_storyboard_capability(settings):
    settings.creation_lab_execution_enabled = True
    assert lab_settings(settings).motion_storyboard_enabled is True
    settings.creation_lab_execution_enabled = False
    assert lab_settings(settings).motion_storyboard_enabled is settings.motion_storyboard_enabled


def test_lab_reel_budget_floor_covers_gauntlet(settings, fake_database):
    settings.motion_ai_reservation_usd_micros = 850_000
    settings.motion_request_budget_usd_micros = 3_700_000
    requests = LabMotionRequests(settings, fake_database, uuid4())
    assert requests.minimum_budget() == 3_400_000
    assert requests._reel_budget_ceiling(2_000_000) == 3_400_000
    assert requests._reel_budget_ceiling(3_000_000) == 3_400_000
    assert requests._reel_budget_ceiling(3_700_000) == 3_700_000
    settings.motion_request_budget_usd_micros = 3_200_000
    assert requests._reel_budget_ceiling(2_000_000) == 3_200_000


@pytest.mark.asyncio
async def test_ensure_reel_budget_updates_flow_v2_row(settings, fake_database):
    settings.motion_ai_reservation_usd_micros = 850_000
    settings.motion_request_budget_usd_micros = 3_700_000
    run = uuid4()
    requests = LabMotionRequests(settings, fake_database, run)
    session = AsyncMock()
    session.execute = AsyncMock()
    out = await requests.ensure_reel_budget(session, {"id": run, "budget_usd_micros": 2_000_000})
    assert out["budget_usd_micros"] == 3_400_000
    session.execute.assert_awaited()
    same = await requests.ensure_reel_budget(session, {"id": run, "budget_usd_micros": 3_400_000})
    assert same["budget_usd_micros"] == 3_400_000


@pytest.mark.parametrize("flow_version", [1, 2])
@pytest.mark.parametrize("origin,storyboard", [("lab", True), ("whatsapp", False)])
async def test_video_draft_has_no_construction_approval(
    settings, fake_database, monkeypatch, flow_version, origin, storyboard
):
    settings.meta_encryption_key = SecretStr(Fernet.generate_key().decode())
    settings.motion_storyboard_enabled = True
    run, source = uuid4(), uuid4()
    requests = LabMotionRequests(settings, fake_database, run)
    monkeypatch.setattr("app.services.message_creation.message_text", lambda *args: "Reel automático")
    requests.context.capture = AsyncMock(return_value={"snapshot": True})
    assert await requests.build_snapshot(
        Mock(),
        {"tenant_id": uuid4(), "business_id": uuid4(), "flow_version": flow_version, "origin": origin},
        LabStart(operation_id=uuid4(), source_attachment_id=source),
    ) == {"snapshot": True}
    request = requests.context.capture.await_args.args[3]
    assert request.source_asset_id == source
    assert not request.review_checkpoints
    assert request.storyboard is storyboard
    assert request.propose_direction and request.automatic_plan


async def test_video_lab_capture_pins_contracts_and_preserves_previous(settings, fake_database, monkeypatch):
    from app.schemas.motion_production import MotionRequest
    from app.services.motion_context import capture_motion_guidance
    from app.services.motion_generation import VIDEO_CAPABILITY_GENERATION_CONTRACT, staged_generation_enabled
    from app.services.motion_quality import QUALITY_CONTRACT
    from app.services.motion_repertoire import capture_repertoire
    from app.services.motion_skills import _SKILLS, load_motion_skill
    from app.services.motion_staging import STAGING_CONTRACT

    settings.meta_encryption_key = SecretStr(Fernet.generate_key().decode())
    settings.motion_storyboard_enabled = True
    settings.creation_lab_execution_enabled = True
    requests = LabMotionRequests(settings, fake_database, uuid4())
    message = "Pausa suave. " * 100
    monkeypatch.setattr("app.services.message_creation.message_text", lambda *args: message)

    async def capture(session, tenant, business, request):
        return {**capture_motion_guidance(request), "request": request.model_dump(mode="json")}

    requests.context.capture = AsyncMock(side_effect=capture)
    snapshot = await requests.build_snapshot(
        Mock(),
        {"tenant_id": uuid4(), "business_id": uuid4(), "origin": "lab"},
        LabStart(operation_id=uuid4(), source_attachment_id=uuid4()),
    )
    assert snapshot["request"]["storyboard"] is True
    assert snapshot["generation_contract"] == VIDEO_CAPABILITY_GENERATION_CONTRACT
    assert snapshot["quality_contract"] == QUALITY_CONTRACT
    assert snapshot["staging_contract"] == STAGING_CONTRACT
    assert snapshot["repertoire"]["id"].startswith("business-video-reel-")
    assert snapshot["repertoire"] == capture_repertoire(snapshot["repertoire"]["id"])
    assert snapshot["skill"]["id"].startswith("instagram-reel-video-v")
    assert staged_generation_enabled(snapshot)
    assert "antes e depois de cada seek" in snapshot["video_scene_visibility_contract"]["rules"]
    body = MotionRequest.model_validate(snapshot["request"])
    assert body.preparation.client_message == message
    assert "".join(d.source_excerpt for d in body.preparation.decisions) == message
    assert capture_motion_guidance(body, previous=snapshot) == snapshot
    # Historical lab requests retain the absence of staging and repertoire.
    old_body = MotionRequest(operation_id=uuid4(), source_asset_id=uuid4(), instruction="Soft")
    old = capture_motion_guidance(old_body)
    for skill, repertoire in [
        ("instagram-reel-video-v15", None),
        ("instagram-reel-video-v15", "business-video-reel-v2"),
        ("instagram-reel-video-v14", "business-video-reel-v1"),
    ]:
        digest = _SKILLS[skill][1]
        old["skill"] = {"id": skill, "sha256": digest, "instructions": load_motion_skill(skill, digest, "reel")}
        if repertoire:
            old["repertoire"] = capture_repertoire(repertoire)
        assert capture_motion_guidance(old_body, previous=old) == old
        assert "staging_contract" not in old


@pytest.mark.parametrize("mutation", ["source", "automatic", "quality", "legacy_contract"])
def test_automatic_video_contract_rejects_incoherent_context(mutation):
    from app.schemas.motion_production import MotionRequest
    from app.services.auth import AuthError
    from app.services.motion_context import capture_motion_guidance
    from app.services.motion_generation import PRODUCTION_GENERATION_CONTRACT, staged_generation_enabled
    from app.services.motion_video_requests import planned_video_request

    body = planned_video_request(MotionRequest(operation_id=uuid4(), source_asset_id=uuid4(), instruction="Soft"))
    context = {**capture_motion_guidance(body), "request": body.model_dump(mode="json")}
    if mutation == "source":
        context["request"]["source_asset_id"] = None
    elif mutation == "automatic":
        context["request"].pop("automatic_plan")
    elif mutation == "quality":
        context.pop("quality_contract")
    else:
        context["generation_contract"] = PRODUCTION_GENERATION_CONTRACT
    with pytest.raises(AuthError, match="MOTION_(PROPOSED_DIRECTION_CONTEXT|QUALITY_CONTRACT)_REQUIRED"):
        staged_generation_enabled(context)


def test_explicit_reel_budget_and_correction_limit_are_lab_only(settings, fake_database):
    settings.creation_lab_execution_enabled = True
    settings.motion_request_budget_usd_micros = 3_700_000
    settings.motion_max_corrections = 0
    settings.creation_lab_reel_budget_usd_micros = 7_500_000
    settings.creation_lab_reel_max_corrections = 1
    lab = LabMotionRequests(settings, fake_database, uuid4())
    customer = LabMotionRequests(settings, fake_database, uuid4(), administrative=False)
    assert lab._reel_budget_ceiling(3_000_000) == lab._reel_budget_ceiling(9_000_000) == 7_500_000
    assert lab.settings.motion_request_budget_usd_micros == 7_500_000
    assert lab.settings.motion_max_corrections == 1
    assert customer.settings.motion_request_budget_usd_micros == 3_700_000
    assert customer.settings.motion_max_corrections == 0


@pytest.mark.parametrize("board,remaining", [({}, 1), ({"visual_corrections": 1}, 0)])
async def test_approved_storyboard_carries_remaining_lab_corrections(board, remaining):
    from app.services.creation_lab_checkpoints import LabMotionStoryboards

    service = object.__new__(LabMotionStoryboards)
    service.requests = Mock()
    service.lab = Mock()
    service.lab.begin = AsyncMock(return_value=({"origin": "lab", "max_corrections": 1}, uuid4(), board))
    row, _, _ = await service.begin_resume(Mock())
    assert row["max_corrections"] == remaining
