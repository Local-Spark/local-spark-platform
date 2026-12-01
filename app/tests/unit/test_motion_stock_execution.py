import hashlib
import io
from contextlib import asynccontextmanager
from types import SimpleNamespace
from unittest.mock import AsyncMock
from uuid import uuid4

import httpx
import pytest
from PIL import Image
from pydantic import SecretStr

from app.adapters.motion_inputs import PreparedMotionInput
from app.adapters.motion_stock_pexels import PexelsStock
from app.services.auth import AuthError
from app.services.motion_stock_execution import MotionStock
from app.tests.unit.test_motion_gallery import context


def jpeg():
    out = io.BytesIO()
    Image.new("RGB", (32, 48), "orange").save(out, format="JPEG")
    return out.getvalue()


def adapter(mode="ready"):
    def handle(request):
        if request.url.host == "api.pexels.com":
            assert request.headers["Authorization"] == "synthetic-test"
            if mode == "http":
                return httpx.Response(429)
            if mode == "large":
                return httpx.Response(200, content=b"a" * (256 * 1024 + 1))
            photo = dict(
                id=7,
                src={"large": "https://images.pexels.com/test.jpg"},
                photographer="Synthetic",
                url="https://www.pexels.com/photo/7/",
            )
            if mode == "host":
                photo["src"]["large"] = "https://untrusted.invalid/photo.jpg"
            return httpx.Response(200, json={"photos": [] if mode == "empty" else [photo, {**photo, "id": 8}]})
        assert "Authorization" not in request.headers
        return httpx.Response(200, content=jpeg() if mode != "invalid" else b"not an image")

    return PexelsStock(SecretStr("synthetic-test"), transport=httpx.MockTransport(handle))


@pytest.mark.parametrize("mode", ["ready", "empty", "http", "large", "host", "invalid"])
async def test_adapter_bounds_deterministic_choice_and_no_key_on_download(mode):
    if mode not in {"ready", "empty"}:
        with pytest.raises(AuthError, match="FETCH_FAILED"):
            await adapter(mode).fetch("abstract texture no faces")
        return
    result = await adapter(mode).fetch("abstract texture no faces")
    if mode == "empty":
        assert result is None
    else:
        assert result[1]["provider_id"] == "7"
        assert result[0].sha256 == hashlib.sha256(jpeg()).hexdigest()


def case(settings):
    settings.motion_stock_execution_enabled = True
    settings.pexels_api_key = SecretStr("synthetic-test")
    settings.motion_stock_budget_usd_micros = 10
    settings.motion_stock_reservation_usd_micros = 10
    effects = SimpleNamespace(
        requests=SimpleNamespace(settings=settings),
        capacity=AsyncMock(return_value=True),
        claim=AsyncMock(),
        received=AsyncMock(),
        payloads=SimpleNamespace(open=AsyncMock()),
    )
    row = {k: uuid4() for k in ["id", "tenant_id", "business_id", "actor_id", "operation_id"]}
    prepared = PreparedMotionInput(context(), (), (), 12000, {"mode": "silent", "tracks": []})
    return MotionStock(effects, adapter()), row, uuid4(), prepared


async def test_claim_before_fetch_pins_bytes_and_preview_and_restore_without_credentials(settings):
    service, row, token, prepared = case(settings)
    result = await service.prepare(row, token, prepared)
    assert result.context["stock_status"] == "ready"
    assert result.assets[-1].sha256 == hashlib.sha256(jpeg()).hexdigest()
    assert result.asset_previews[-1][1].png.startswith(b"\x89PNG")
    saved = service.effects.received.await_args.args[3]
    service.effects.payloads.open.return_value = saved
    settings.pexels_api_key = None
    restore_session(service, {"state": "received", "response_ciphertext": "encrypted"})
    restored = await service.prepare(row, token, prepared, restore=True)
    assert restored.assets == result.assets
    service.effects.claim.assert_awaited_once()
    saved["provenance"]["sha256"] = "0" * 64
    with pytest.raises(AuthError, match="BYTES_CHANGED"):
        await service.prepare(row, token, prepared, restore=True)


def restore_session(service, saved):
    from types import MethodType

    from app.services.motion_effects import MotionEffects

    service.effects.read_response = MethodType(MotionEffects.read_response, service.effects)

    @asynccontextmanager
    async def transaction(*args):
        yield SimpleNamespace(
            execute=AsyncMock(return_value=SimpleNamespace(mappings=lambda: SimpleNamespace(one_or_none=lambda: saved)))
        )

    service.effects.requests.database = SimpleNamespace(transaction=transaction)


@pytest.mark.parametrize("state", ["legacy", "disabled", "budget", "cap", "empty", "missing", "uncertain"])
async def test_gates_and_restore_never_dispatch_again(settings, state):
    service, row, token, prepared = case(settings)
    if state == "legacy":
        prepared.context.pop("stock_complement_contract")
    elif state == "disabled":
        settings.motion_stock_execution_enabled = False
    elif state == "budget":
        settings.motion_stock_budget_usd_micros = 1
    elif state == "cap":
        service.effects.capacity.return_value = False
    elif state == "empty":
        service.provider = adapter("empty")
    elif state == "missing":
        restore_session(service, None)
    else:
        restore_session(service, {"state": "claimed", "response_ciphertext": None})
    if state == "uncertain":
        with pytest.raises(AuthError, match="OUTCOME_UNCERTAIN"):
            await service.prepare(row, token, prepared, restore=True)
    else:
        await service.prepare(row, token, prepared, restore=state == "missing")
    if state != "empty":
        service.effects.claim.assert_not_awaited()
