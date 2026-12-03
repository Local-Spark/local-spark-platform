"""Verified terminal uploads remain playable independently of the quality verdict."""

import hashlib
from contextlib import asynccontextmanager
from types import SimpleNamespace
from unittest.mock import AsyncMock
from uuid import uuid4, uuid5

import pytest

from app.services.auth import AuthError
from app.services.creation_lab_uploaded_version import recover_uploaded_version


@pytest.mark.parametrize("case", ["recover", "exists", "changed", "storage", "running", "unrelated", "no-render"])
async def test_recover_only_matching_terminal_candidate(case):
    actor, run, tenant, business, event = (uuid4() for _ in range(5))
    row = dict(
        origin="lab",
        state="running" if case == "running" else "uncertain",
        execution_event_id=event,
        tenant_id=tenant,
        business_id=business,
    )
    data = b"synthetic"
    sha = hashlib.sha256(data).hexdigest()
    receipt = {"object_key": f"motion/{tenant}/{business}/{run}/0/{sha}.mp4", "sha256": sha}
    upload = uuid4() if case == "unrelated" else uuid5(run, "upload:0")
    proof = None if case == "no-render" else {"value": {"sha256": sha}}
    artifact = uuid5(uuid5(run, "render:0"), "artifact")
    session = SimpleNamespace(
        execute=AsyncMock(
            return_value=SimpleNamespace(
                all=lambda: [(uuid4(), {"value": {"object_key": "page"}}), (upload, {"value": receipt})]
            )
        ),
        scalar=AsyncMock(side_effect=[proof, None if case == "exists" else artifact]),
    )

    @asynccontextmanager
    async def transaction(*args):
        yield session

    execution = SimpleNamespace(
        database=SimpleNamespace(transaction=transaction),
        guard=AsyncMock(side_effect=[row, {**row, "execution_event_id": uuid4() if case == "changed" else event}]),
        cipher=SimpleNamespace(open=lambda x: x),
        event=AsyncMock(),
    )
    store = SimpleNamespace(get_video=AsyncMock(return_value=b"different" if case == "storage" else data))
    if case == "storage":
        with pytest.raises(AuthError, match="MOTION_STORAGE_BYTES_CHANGED"):
            await recover_uploaded_version(execution, store, actor, run)
    else:
        assert await recover_uploaded_version(execution, store, actor, run) == (
            artifact if case in {"recover", "exists"} else None
        )
    assert execution.event.await_count == int(case == "recover")
