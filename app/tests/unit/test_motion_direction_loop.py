"""B1 executes bounded direction repair through the same run and effect ledger."""

from dataclasses import replace
from unittest.mock import AsyncMock
from uuid import uuid5

import pytest

from app.schemas.motion_production import MotionReview
from app.services.auth import AuthError
from app.services.motion_direction_loop import DIRECTION_LOOP_CONTRACT, priority_gap, replan_direction
from app.services.motion_protocols import MotionModelResult
from app.tests.unit.test_motion_ai import composition, frame, review_data
from app.tests.unit.test_motion_gallery import composition as gallery_composition
from app.tests.unit.test_motion_gallery import context as gallery_context
from app.tests.unit.test_motion_orchestrator import review, stub_render, unit_case  # noqa: F401


def direction_review(previous=False):
    data = review_data(revise=True, previous=frame() if previous else None)
    data["verdict"] = "reject"
    data["issues"][0].update(repair_kind="direction", actionable=False)
    return MotionReview.model_validate(data)


def test_priority_gap_is_first_major_by_time():
    data = review_data(revise=True)
    data["verdict"] = "reject"
    data["issues"][0].update(repair_kind="direction", actionable=False, severity="major", at_ms=800)
    second = {**data["issues"][0], "at_ms": 200, "problem": "Earlier gap", "correction": "Fix early"}
    data["issues"].append(second)
    review = MotionReview.model_validate(data)
    gap = priority_gap(review)
    assert gap is not None and gap["at_ms"] == 200 and gap["problem"] == "Earlier gap"


def prepare(c):
    ctx = gallery_context()
    ctx.pop("design_system_contract")
    ctx.pop("editorial_process_contract")
    p = replace(
        c.prepared,
        context={
            **ctx,
            "direction_loop_contract": DIRECTION_LOOP_CONTRACT,
            "source": {"duration_ms": 1000},
            "output": {"duration_ms": 800},
            "video_audio_edl": [],
        },
    )
    c.runner.effects.capacity = AsyncMock(return_value=True)
    c.runner.construct = AsyncMock(return_value=(p, gallery_composition(ctx)))
    return p


@pytest.mark.parametrize("second_failure", [False, True])
async def test_review_replans_once_then_completes_or_reports_ceiling(unit_case, second_failure):  # noqa: F811
    c = unit_case
    p = prepare(c)
    p.context["direction_loop_contract"] = {**p.context["direction_loop_contract"], "max_replans": 1}
    stub_render(c)
    c.runner.effects.model.side_effect = [
        MotionModelResult(review=direction_review()),
        MotionModelResult(review=direction_review(previous=True)) if second_failure else review(previous=True),
    ]
    if second_failure:
        with pytest.raises(AuthError, match="REVISION_LIMIT"):
            await c.runner.produce(c.row, c.token, p, composition())
    else:
        assert await c.runner.produce(c.row, c.token, p, composition()) == "completed"
        c.runner.complete.assert_awaited_once()
    c.runner.construct.assert_awaited_once()
    c.runner.record_review.assert_awaited()
    op = uuid5(c.row["operation_id"], "direction-replan:1")
    assert c.runner.effects.claim.await_args.args[2] == op
    assert c.runner.construct.await_args.args[0]["id"] == c.row["id"]
    assert c.runner.construct.await_args.args[0]["operation_id"] == op
    assert c.runner.construct.await_args.args[2].context["creative_brief_sha256"] == p.context["creative_brief_sha256"]
    assert "video_audio_edl" not in c.runner.construct.await_args.args[2].context
    assert c.runner.render.await_count == 2


@pytest.mark.parametrize(
    "change,code",
    [
        ("legacy", "REVISION_REQUIRED"),
        ("contract", "LOOP_INVALID"),
        ("ceiling", "REVISION_LIMIT"),
        ("budget", "BUDGET_REQUIRED"),
        ("evidence", "EVIDENCE_REQUIRED"),
    ],
)
async def test_limits_before_new_effect(unit_case, change, code):  # noqa: F811
    c = unit_case
    p = prepare(c)
    critique = direction_review()
    number = 0
    if change == "legacy":
        p = replace(p, context={})
    elif change == "contract":
        p = replace(p, context={**p.context, "direction_loop_contract": {"version": "other"}})
    elif change == "ceiling":
        number = c.row["max_corrections"]
    elif change == "budget":
        c.runner.effects.capacity.return_value = False
    else:
        critique = critique.model_copy(update={"issues": ()})
    with pytest.raises(AuthError, match=code):
        await replan_direction(c.runner, c.row, c.token, p, critique, number=number, replans=0, mp4_sha256="b" * 64)
    c.runner.effects.claim.assert_not_awaited()


async def test_manual_checkpoints_keep_the_human_handoff(unit_case):  # noqa: F811
    c = unit_case
    p = prepare(c)
    p.context["request"]["review_checkpoints"] = True
    with pytest.raises(AuthError, match="REVISION_REQUIRED"):
        await replan_direction(
            c.runner, c.row, c.token, p, direction_review(), number=0, replans=0, mp4_sha256="a" * 64
        )
    c.runner.construct.assert_not_awaited()
