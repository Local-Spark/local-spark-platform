"""Restoration reads the same durable store that captured the effect."""

from contextlib import asynccontextmanager
from types import SimpleNamespace
from unittest.mock import AsyncMock, Mock
from uuid import uuid4

import pytest

from app.services.auth import AuthError
from app.services.creation_lab_motion_effects import LabMotionEffects
from app.services.motion_effects import MotionEffects


@pytest.mark.parametrize("lab", [False, True])
@pytest.mark.parametrize("case", ["missing", "pending", "received"])
async def test_effect_response_uses_own_store_outside_transaction(settings, lab, case):
    active = False
    row = {key: uuid4() for key in ("id", "tenant_id", "business_id", "actor_id")}
    operation = uuid4()
    value = {"status": "ready", "data": "synthetic"}
    field = "payload_ciphertext" if lab else "response_ciphertext"
    saved = None if case == "missing" else {"state": case, field: "encrypted" if case == "received" else None}
    session = SimpleNamespace(
        execute=AsyncMock(return_value=SimpleNamespace(mappings=lambda: SimpleNamespace(one_or_none=lambda: saved)))
    )

    @asynccontextmanager
    async def transaction(*args):
        nonlocal active
        active = True
        try:
            yield session
        finally:
            active = False

    def decode(ciphertext):
        assert not active
        assert ciphertext == "encrypted"
        return {"value": value}

    requests = SimpleNamespace(
        settings=settings,
        database=SimpleNamespace(transaction=transaction),
        context=SimpleNamespace(open=Mock(side_effect=decode)),
    )
    if lab:
        effects = LabMotionEffects(requests, row["id"])
        effects.execution.guard = AsyncMock()
    else:
        effects = MotionEffects(requests, Mock())

        async def open_payload(current, ciphertext):
            return decode(ciphertext)["value"]

        effects.payloads.open = AsyncMock(side_effect=open_payload)
    result = await effects.read_response(row, operation)
    assert result == (None if case == "missing" else (case, value if case == "received" else None))
    sql, params = session.execute.await_args.args
    assert params["operation"] == operation
    if lab:
        assert "FROM creation_lab_effects" in str(sql) and "t.slot='response'" in str(sql)
        assert params["run"] == row["id"]
        effects.execution.guard.assert_awaited_once_with(
            session, row["actor_id"], row["id"], "admin.creation_lab.effect.read", read_only=True
        )
    else:
        assert "FROM motion_effects" in str(sql)
        assert params["request"] == row["id"] and params["tenant"] == row["tenant_id"]


async def test_lab_restore_rejects_other_run_before_reading(settings):
    requests = SimpleNamespace(settings=settings, database=Mock())
    effects = LabMotionEffects(requests, uuid4())
    with pytest.raises(AuthError, match="CREATION_LAB_RUN_MISMATCH"):
        await effects.read_response({"id": uuid4()}, uuid4())
    requests.database.transaction.assert_not_called()
