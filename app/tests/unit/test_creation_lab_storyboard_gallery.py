"""A 37-frame gallery reads the encrypted board once, outside DB locks."""

import base64
import hashlib
from contextlib import asynccontextmanager
from types import SimpleNamespace
from unittest.mock import AsyncMock, Mock
from uuid import uuid4

import pytest
from fastapi import Response

from app.api.v1.creation_lab import lab_storyboard_gallery
from app.services.auth import AuthError
from app.services.creation_lab_storyboard_gallery import storyboard_gallery


@pytest.mark.parametrize("case", ["ok", "empty", "missing", "expired", "purged", "changed", "revoked", "corrupt"])
async def test_gallery_reads_one_board_and_rechecks_metadata(settings, case):
    active = False
    queries = []
    reads = 0
    trace = uuid4()
    data = b"synthetic png"
    manifest = {
        "data": base64.b64encode(data).decode(),
        "sha256": hashlib.sha256(data).hexdigest(),
        "size_bytes": len(data),
    }
    if case == "corrupt":
        manifest["size_bytes"] = 1

    async def execute(statement, params):
        nonlocal reads
        reads += 1
        queries.append(str(statement))
        row = {
            "trace_id": trace,
            "content_sha256": "changed" if case == "changed" and reads == 2 else "sha",
            "missing_payload": case == "purged",
            "expired": case == "expired",
            "payload_ciphertext": "board",
        }
        result = Mock()
        result.mappings.return_value.one_or_none.return_value = None if case == "missing" else row
        return result

    @asynccontextmanager
    async def transaction(*args):
        nonlocal active
        active = True
        try:
            yield SimpleNamespace(execute=execute)
        finally:
            active = False

    def decode(ciphertext):
        assert not active
        return {"value": {"frames": [] if case == "empty" else [manifest] * 37}}

    guard = AsyncMock()
    if case == "revoked":
        guard.side_effect = [None, AuthError("CREATION_LAB_RUN_NOT_FOUND", 404)]
    requests = SimpleNamespace(
        settings=settings,
        run_id=uuid4(),
        database=SimpleNamespace(transaction=transaction),
        execution=SimpleNamespace(guard=guard),
        context=SimpleNamespace(open=Mock(side_effect=decode)),
    )
    errors = {
        "missing": "CREATION_LAB_CHECKPOINT_NOT_FOUND",
        "expired": "CREATION_LAB_TRACE_EXPIRED",
        "purged": "CREATION_LAB_TRACE_EXPIRED",
        "changed": "MOTION_STORYBOARD_BYTES_CHANGED",
        "revoked": "CREATION_LAB_RUN_NOT_FOUND",
        "corrupt": "MOTION_STORYBOARD_BYTES_CHANGED",
    }
    if case in errors:
        with pytest.raises(AuthError, match=errors[case]):
            await storyboard_gallery(requests, uuid4())
    else:
        result = await storyboard_gallery(requests, uuid4())
        assert result == {"content_sha256": "sha", "frames": [] if case == "empty" else [manifest["data"]] * 37}
        requests.context.open.assert_called_once_with("board")
        assert len(queries) == 2
        assert ",t.payload_ciphertext\n" in queries[0]
        assert ",t.payload_ciphertext\n" not in queries[1]
    assert all(call.kwargs["read_only"] for call in guard.await_args_list)


async def test_gallery_route_is_private_no_store(settings, monkeypatch):
    service = AsyncMock(return_value={"content_sha256": "sha", "frames": []})
    monkeypatch.setattr("app.services.creation_lab_storyboard_gallery.storyboard_gallery", service)
    request = SimpleNamespace(app=SimpleNamespace(state=SimpleNamespace(settings=settings, database=Mock())))
    response = Response()
    actor, run = uuid4(), uuid4()
    assert await lab_storyboard_gallery(request, response, actor, run) == service.return_value
    assert response.headers["Cache-Control"] == "no-store"
    assert response.headers["X-Content-Type-Options"] == "nosniff"
    assert service.await_args.args[0].run_id == run
    assert service.await_args.args[1] == actor
