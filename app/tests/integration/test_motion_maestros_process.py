"""New process receipts use restricted PostgreSQL; providers and media are synthetic."""

from dataclasses import replace
from types import SimpleNamespace
from unittest.mock import AsyncMock
from uuid import UUID, uuid5

import pytest
from pydantic import SecretStr
from sqlalchemy import text

from app.services.auth import AuthError
from app.services.motion_direction_loop import replan_direction
from app.services.motion_stock_execution import MotionStock
from app.tests.integration.test_motion_production import motion_case  # noqa: F401
from app.tests.unit.test_motion_direction_loop import direction_review
from app.tests.unit.test_motion_gallery import composition, context
from app.tests.unit.test_motion_stock_execution import adapter

pytestmark = pytest.mark.integration


async def begin(c):
    await c.requests.create(c.tenant, c.business, c.actor, c.body)
    return await c.requests.begin(c.tenant, c.business, c.actor, c.body.operation_id, UUID(c.event.event_id))


async def test_direction_replan_receipt_commits_before_builder_and_duplicate_cannot_dispatch(motion_case):  # noqa: F811
    c = motion_case
    row, token = await begin(c)
    ctx = {**context(), "source": {"duration_ms": 1000}, "output": {"duration_ms": 1000}}
    prepared = replace(c.inputs.prepare.return_value, context=ctx)
    op = uuid5(row["operation_id"], "direction-replan:1")

    async def construct(*args):
        async with c.database.transaction(c.tenant, c.actor) as session:
            saved = (
                (
                    await session.execute(
                        text("SELECT kind,state,response_ciphertext FROM motion_effects WHERE operation_id=:op"),
                        {"op": op},
                    )
                )
                .mappings()
                .one()
            )
            assert saved["kind"] == "correct" and saved["state"] == "received"
            assert (
                c.requests.context.open(saved["response_ciphertext"])["creative_brief_sha256"]
                == ctx["creative_brief_sha256"]
            )
        return prepared, composition(ctx)

    c.runner.construct = AsyncMock(side_effect=construct)
    await replan_direction(c.runner, row, token, prepared, direction_review(), number=0, replans=0, mp4_sha256="a" * 64)
    with pytest.raises(AuthError, match="ALREADY_CLAIMED"):
        await replan_direction(
            c.runner, row, token, prepared, direction_review(), number=0, replans=0, mp4_sha256="a" * 64
        )
    c.runner.construct.assert_awaited_once()


async def test_stock_claim_before_mock_http_and_restore_same_bytes_with_dispatch_disabled(motion_case):  # noqa: F811
    c = motion_case
    row, token = await begin(c)
    cfg = c.requests.settings
    cfg.motion_stock_execution_enabled = True
    cfg.pexels_api_key = SecretStr("synthetic-test")
    cfg.motion_stock_budget_usd_micros = 10
    cfg.motion_stock_reservation_usd_micros = 10
    prepared = replace(c.inputs.prepare.return_value, context=context())
    op = uuid5(row["operation_id"], "stock-complement:0")

    async def fetch(query):
        async with c.database.transaction(c.tenant, c.actor) as session:
            assert (
                await session.scalar(text("SELECT state FROM motion_effects WHERE operation_id=:op"), {"op": op})
                == "claimed"
            )
        return await adapter().fetch(query)

    provider = SimpleNamespace(fetch=AsyncMock(side_effect=fetch))
    service = MotionStock(c.runner.effects, provider)
    ready = await service.prepare(row, token, prepared)
    cfg.motion_stock_execution_enabled = False
    cfg.pexels_api_key = None
    restored = await service.prepare(row, token, prepared, restore=True)
    assert ready.assets == restored.assets and ready.context == restored.context
    provider.fetch.assert_awaited_once()
