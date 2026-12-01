from dataclasses import dataclass
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock
from uuid import uuid4

import pytest

from app.services.auth import AuthError
from app.services.motion_approved_insert import ASSET, insert_descriptor, insert_scene_init, restore_insert


@dataclass
class Input:
    assets: tuple
    context: dict
    duration_ms: int


@pytest.mark.parametrize("bounds", [(0, 0, 0), (1, 2, 1), (-1, 4, 0), (True, 3, 0)])
def test_invalid_interval(bounds):
    with pytest.raises(AuthError, match="MOTION_APPROVED_INSERT_INVALID"):
        insert_descriptor(b"0000ftyp0000", *bounds, "draw")


@pytest.mark.asyncio
async def test_restore_verified_private_insert():
    import base64

    data = b"0000ftyp0000"
    spec = insert_descriptor(data, 1, 24, 5, "draw") | {"receipt_id": str(uuid4())}
    prepared = Input((), {}, 1000)
    db = AsyncMock()
    transaction = MagicMock()
    transaction.__aenter__.return_value = db
    receipt = {"approved_insert": spec, "approved_insert_bytes": base64.b64encode(data).decode()}
    requests = SimpleNamespace(database=MagicMock(), execution=AsyncMock(), context=MagicMock())
    requests.database.transaction.return_value = transaction
    requests.context.open.return_value = {"value": receipt}
    row = {"actor_id": uuid4(), "id": uuid4()}
    result = await restore_insert(requests, row, prepared, spec)
    assert result.assets[0].id == ASSET and result.assets[0].data == data
    assert insert_scene_init({}) == ""
    assert ASSET in insert_scene_init(result.context)
    with pytest.raises(AuthError, match="MOTION_APPROVED_INSERT_CHANGED"):
        await restore_insert(requests, row, result, spec)
    with pytest.raises(AuthError, match="MOTION_APPROVED_INSERT_INVALID"):
        await restore_insert(requests, row, Input((), {}, 100), spec)
    db.scalar.return_value = None
    with pytest.raises(AuthError, match="CREATION_LAB_TRACE_EXPIRED"):
        await restore_insert(requests, row, prepared, spec)


def test_capture_includes_both_sides_of_approved_return():
    from app.services.motion_storyboard_frames import storyboard_moments
    from app.services.motion_temporal import POLICY_V4
    from app.tests.unit.test_motion_staging import staged_composition

    ctx = {"creative_contract": {"temporal_review": POLICY_V4}}
    spec = insert_descriptor(b"0000ftyp0000", 3, 20, 4, "return")
    moments = storyboard_moments(staged_composition(), ctx | {"approved_visual_insert": spec})
    assert {16, 19, 20, 21} <= {m["frame_index"] for m in moments}
    assert len(moments) <= POLICY_V4["max_frames"]
