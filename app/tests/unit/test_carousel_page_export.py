import hashlib
from types import SimpleNamespace
from unittest.mock import AsyncMock
from uuid import uuid4

import pytest

from app.services.auth import AuthError
from app.services.content_pieces import PieceArtifact
from app.services.creation_lab_carousel import export_pages, page_duration_ms


@pytest.mark.parametrize(
    ("message", "duration"), [("Faça um carrossel", 6000), ("5 segundos por página", 5000), ("8s em cada página", 8000)]
)
def test_page_timing(message, duration):
    assert page_duration_ms(message) == duration


@pytest.mark.parametrize("message", ["4 segundos por página", "9s por página", "80s por página"])
def test_unavailable_timing_asks_for_page_duration(message):
    with pytest.raises(AuthError, match="MOTION_CAROUSEL_PAGE_DURATION_REQUIRED"):
        page_duration_ms(message)


async def test_partial_export_reuses_received_page_in_order(monkeypatch):
    master = b"synthetic"
    files = {"sequence": master}
    receipts = {}

    async def read(_, op):
        return receipts.get(op)

    async def claim(_, token, op, kind, binding):
        assert op not in receipts
        receipts[op] = ("claimed", None)

    async def receive(_, token, op, result):
        assert receipts[op][0] == "claimed"
        receipts[op] = ("received", result)

    async def put(key, media):
        files[key] = media.data

    args = dict(operation_id=uuid4(), tenant_id=uuid4(), business_id=uuid4(), id=uuid4(), snapshot_ciphertext="snap")
    store = SimpleNamespace(get_video=AsyncMock(side_effect=lambda key: files[key]), put=AsyncMock(side_effect=put))
    snapshot = {"carousel_sequence": {"page_duration_ms": 5000, "page_starts_ms": [0, 5000, 10000]}}
    runner = SimpleNamespace(
        store=store,
        effects=SimpleNamespace(read_response=read, claim=claim, received=receive),
        requests=SimpleNamespace(context=SimpleNamespace(open=lambda _: snapshot)),
    )
    encode = AsyncMock(side_effect=[b"one", RuntimeError("encoder stopped"), b"two", b"three"])
    monkeypatch.setattr("app.adapters.motion_carousel_media.export_page", encode)
    artifact = PieceArtifact(uuid4(), "sequence", hashlib.sha256(master).hexdigest(), "video/mp4", len(master))
    version = uuid4()
    with pytest.raises(RuntimeError, match="encoder stopped"):
        await export_pages(runner, args, uuid4(), version, artifact)
    pages = await export_pages(runner, args, uuid4(), version, artifact)
    assert [files[p.artifact.object_key] for p in pages] == [b"one", b"two", b"three"]
    assert store.put.await_count == 3 and encode.await_count == 4


async def test_selective_revision_encodes_only_requested_page(monkeypatch):
    original = [b"cover", b"detail", b"invitation"]
    files = {f"prior/{i}": data for i, data in enumerate(original)}
    files["new-master"] = b"one approved page"
    pages = [
        {
            "position": i + 1,
            "object_key": f"prior/{i}",
            "size_bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
            "duration_ms": 6000,
        }
        for i, data in enumerate(original)
    ]
    snapshot = {
        "carousel_revision": {"version": str(uuid4()), "position": 2, "pages": pages},
        "carousel_sequence": {"page_duration_ms": 6000, "page_starts_ms": [0]},
    }

    async def put(key, media):
        files[key] = media.data

    effects = SimpleNamespace(read_response=AsyncMock(return_value=None), claim=AsyncMock(), received=AsyncMock())
    store = SimpleNamespace(get_video=AsyncMock(side_effect=files.__getitem__), put=AsyncMock(side_effect=put))
    runner = SimpleNamespace(
        store=store, effects=effects, requests=SimpleNamespace(context=SimpleNamespace(open=lambda _: snapshot))
    )
    encode = AsyncMock(return_value=b"updated detail")
    monkeypatch.setattr("app.adapters.motion_carousel_media.export_page", encode)
    data = files["new-master"]
    artifact = PieceArtifact(uuid4(), "new-master", hashlib.sha256(data).hexdigest(), "video/mp4", len(data))
    result = await export_pages(
        runner,
        {"id": uuid4(), "tenant_id": uuid4(), "business_id": uuid4(), "snapshot_ciphertext": "snap"},
        uuid4(),
        uuid4(),
        artifact,
    )
    assert [files[p.artifact.object_key] for p in result] == [original[0], b"updated detail", original[2]]
    assert [result[i].artifact.sha256 for i in (0, 2)] == [pages[i]["sha256"] for i in (0, 2)]
    assert encode.await_count == store.put.await_count == 1
