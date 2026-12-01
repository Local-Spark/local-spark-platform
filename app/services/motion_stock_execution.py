"""One optional stock search per run, claimed durably before IO; restore only from pinned bytes."""

import base64
import hashlib
import io
from dataclasses import replace
from typing import Any
from uuid import UUID, uuid5

from PIL import Image

from app.adapters.motion_html_renderer import RenderAsset, RenderedFrame
from app.adapters.motion_inputs import PreparedMotionInput
from app.adapters.motion_stock_pexels import PexelsStock
from app.services.auth import AuthError
from app.services.motion_effects import MotionEffects
from app.services.motion_stock import stock_eligibility


class MotionStock:
    def __init__(self, effects: MotionEffects, provider: PexelsStock | None = None):
        self.effects, self.provider = effects, provider

    async def prepare(
        self, row: dict[str, Any], token: UUID, prepared: PreparedMotionInput, *, restore: bool = False
    ) -> PreparedMotionInput:
        if prepared.context.get("stock_complement_contract") is None:
            return prepared
        settings = self.effects.requests.settings
        reserve = settings.motion_stock_reservation_usd_micros
        configured = bool(settings.motion_stock_execution_enabled and settings.pexels_api_key and reserve > 0)
        state = stock_eligibility(
            prepared.context,
            configured=configured,
            budget=settings.motion_stock_budget_usd_micros if reserve <= settings.motion_stock_budget_usd_micros else 0,
        )
        operation = uuid5(row["operation_id"], "stock-complement:0")
        if restore:
            saved = await self.effects.read_response(row, operation)
            if saved is None:
                return self.status(prepared, "stock_not_selected")
            if saved[0] != "received" or saved[1] is None:
                raise AuthError("MOTION_STOCK_OUTCOME_UNCERTAIN", 409)
            result = saved[1]
        else:
            if state != "stock_candidate":
                return self.status(prepared, state)
            if not await self.effects.capacity(row, token, reserve):
                return self.status(prepared, "stock_budget_unavailable")
            brief = prepared.context["creative_brief"]
            # Only a neutral atmospheric query; never a customer/business/product search.
            query = prepared.context["stock_complement_contract"]["queries"][brief["envelope"]["music_mood"]]
            await self.effects.claim(
                row,
                token,
                operation,
                "generate",
                dict(
                    purpose="stock_complement",
                    query=query,
                    music_mood=brief["envelope"]["music_mood"],
                    creative_brief_sha256=prepared.context["creative_brief_sha256"],
                    quota_requests=1,
                ),
                reserve,
            )
            assert settings.pexels_api_key is not None
            fetched = await (self.provider or PexelsStock(settings.pexels_api_key)).fetch(query)
            result = {"status": "stock_no_match"}
            if fetched is not None:
                media, provenance = fetched
                result = dict(
                    status="ready",
                    data=base64.b64encode(media.data).decode(),
                    mime_type=media.mime_type,
                    provenance=provenance,
                )
            await self.effects.received(row, token, operation, result, 0)
        if result["status"] != "ready":
            return self.status(prepared, result["status"])
        data = base64.b64decode(result["data"], validate=True)
        provenance = result["provenance"]
        if hashlib.sha256(data).hexdigest() != provenance["sha256"]:
            raise AuthError("MOTION_STOCK_BYTES_CHANGED", 409)
        asset = RenderAsset("assets/stock-complement.jpg", result["mime_type"], data, provenance["sha256"])
        material = dict(
            **provenance,
            asset_id=asset.id,
            kind="stock_complement",
            role="stock_complement",
            identity_rule="Atmosphere/metaphor only; never evidence of the business. Credit in provenance.",
        )
        with Image.open(io.BytesIO(data)) as picture:
            preview = picture.convert("RGB")
            preview.thumbnail((512, 512))
            output = io.BytesIO()
            preview.save(output, format="PNG")
            png = output.getvalue()
        return replace(
            prepared,
            asset_previews=(
                *prepared.asset_previews,
                (asset.id, RenderedFrame(0, png, hashlib.sha256(png).hexdigest())),
            ),
            assets=(*prepared.assets, asset),
            context={
                **prepared.context,
                "stock_status": "ready",
                "available_materials": [*prepared.context.get("available_materials", []), material],
            },
        )

    @staticmethod
    def status(prepared: PreparedMotionInput, status: str) -> PreparedMotionInput:
        return replace(prepared, context={**prepared.context, "stock_status": status})
