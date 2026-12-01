"""Durable temporal person mattes; restore sealed bytes, including historical ellipse results."""

import asyncio
import base64
import hashlib
import io
import math
import subprocess
import tempfile
from dataclasses import replace
from pathlib import Path
from typing import Any
from uuid import UUID, uuid5

from PIL import Image

from app.adapters.motion_html_renderer import RenderAsset
from app.adapters.motion_inputs import PreparedMotionInput
from app.services.auth import AuthError
from app.services.motion_effects import MotionEffects
from app.services.motion_person_mask import MATTE_ASSET, PERSON_MASK_CONTRACT


def local_ellipse_matte(frame: bytes, *, width: int | None = None, height: int | None = None) -> bytes:
    """Versioned local adapter: soft elliptical alpha over the source frame (no invented identity)."""
    with Image.open(io.BytesIO(frame)) as picture:
        rgba = picture.convert("RGBA")
    w, h = rgba.size
    if width and height and (w, h) != (width, height):
        rgba = rgba.resize((width, height), Image.Resampling.BILINEAR)
        w, h = rgba.size
    alpha = Image.new("L", (w, h), 0)
    pixels = alpha.load()
    assert pixels is not None
    cx, cy = w * 0.5, h * 0.42
    rx, ry = w * 0.38, h * 0.48
    for y in range(h):
        for x in range(w):
            nx = (x + 0.5 - cx) / rx
            ny = (y + 0.5 - cy) / ry
            d = math.hypot(nx, ny)
            if d <= 0.78:
                pixels[x, y] = 255
            elif d < 1.0:
                pixels[x, y] = int(255 * (1.0 - (d - 0.78) / 0.22))
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    out.putalpha(alpha)
    buffer = io.BytesIO()
    out.save(buffer, format="PNG")
    return buffer.getvalue()


def extract_source_frame(video: bytes, *, at_ms: int = 1000) -> bytes:
    with tempfile.TemporaryDirectory() as folder:
        source = Path(folder) / "source.mp4"
        frame = Path(folder) / "frame.png"
        source.write_bytes(video)
        subprocess.run(
            [
                "ffmpeg",
                "-nostdin",
                "-v",
                "error",
                "-ss",
                f"{at_ms / 1000:.3f}",
                "-i",
                str(source),
                "-frames:v",
                "1",
                "-f",
                "image2",
                str(frame),
            ],
            check=True,
            capture_output=True,
        )
        return frame.read_bytes()


class MotionPersonMask:
    def __init__(self, effects: MotionEffects):
        self.effects = effects

    async def prepare(
        self, row: dict[str, Any], token: UUID, prepared: PreparedMotionInput, *, restore: bool = False
    ) -> PreparedMotionInput:
        if prepared.context.get("person_mask_contract") is None:
            return prepared
        if prepared.context.get("person_mask_contract", {}).get("version") != PERSON_MASK_CONTRACT["version"]:
            raise AuthError("MOTION_PERSON_MASK_CONTRACT_INVALID", 409)
        settings = self.effects.requests.settings
        reserve = settings.motion_person_mask_reservation_usd_micros
        temporal = prepared.context["person_mask_contract"].get("adapter") == "rvm-onnx-v1"
        configured = bool(settings.motion_person_mask_execution_enabled)
        model_path = getattr(settings, "motion_person_mask_model_path", "")
        if temporal and not model_path and not restore:
            return self.status(prepared, "person_mask_not_configured")
        operation = uuid5(row["operation_id"], "person-mask:0")
        if restore:
            saved = await self.effects.read_response(row, operation)
            if saved is None:
                return self.status(prepared, "person_mask_not_selected")
            if saved[0] != "received" or saved[1] is None:
                raise AuthError("MOTION_PERSON_MASK_OUTCOME_UNCERTAIN", 409)
            result = saved[1]
        else:
            if not configured:
                return self.status(prepared, "person_mask_not_configured")
            if reserve > 0 and settings.motion_person_mask_budget_usd_micros < reserve:
                return self.status(prepared, "person_mask_budget_unavailable")
            if reserve > 0 and not await self.effects.capacity(row, token, reserve):
                return self.status(prepared, "person_mask_budget_unavailable")
            source = next((a for a in prepared.assets if a.id == "assets/source.mp4"), None)
            if source is None:
                return self.status(prepared, "person_mask_source_missing")
            await self.effects.claim(
                row,
                token,
                operation,
                "generate",
                dict(
                    purpose="person_mask",
                    adapter=prepared.context["person_mask_contract"]["adapter"],
                    creative_brief_sha256=prepared.context.get("creative_brief_sha256"),
                ),
                reserve,
            )
            try:
                if temporal:
                    from app.adapters.motion_person_matting import video_mattes

                    sheets, timeline = await asyncio.to_thread(video_mattes, source.data, model_path)
                    matte = sheets[0]
                else:
                    frame = await asyncio.to_thread(extract_source_frame, source.data)
                    matte = await asyncio.to_thread(local_ellipse_matte, frame)
            except (ImportError, OSError, subprocess.SubprocessError, ValueError):
                result = {"status": "person_mask_failed"}
            else:
                result = {
                    "status": "ready",
                    "data": base64.b64encode(matte).decode(),
                    "mime_type": "image/png",
                    "sha256": hashlib.sha256(matte).hexdigest(),
                    "adapter": prepared.context["person_mask_contract"]["adapter"],
                }
                if temporal:
                    result["timeline"] = timeline
                    result["sheets"] = [
                        {"data": base64.b64encode(sheet).decode(), "sha256": hashlib.sha256(sheet).hexdigest()}
                        for sheet in sheets
                    ]
                    result["source_sha256"] = source.sha256
            await self.effects.received(row, token, operation, result, 0)
        if result["status"] != "ready":
            return self.status(prepared, result["status"])
        data = base64.b64decode(result["data"], validate=True)
        if hashlib.sha256(data).hexdigest() != result["sha256"]:
            raise AuthError("MOTION_PERSON_MASK_BYTES_CHANGED", 409)
        asset = RenderAsset(MATTE_ASSET, result["mime_type"], data, result["sha256"])
        extra_assets = []
        timeline_context = {}
        if "timeline" in result:
            source = next((a for a in prepared.assets if a.id == "assets/source.mp4"), None)
            if source is None or source.sha256 != result["source_sha256"]:
                raise AuthError("MOTION_PERSON_MASK_SOURCE_CHANGED", 409)
            sheet_ids = [MATTE_ASSET]
            for index, sheet in enumerate(result["sheets"]):
                body = base64.b64decode(sheet["data"], validate=True)
                if hashlib.sha256(body).hexdigest() != sheet["sha256"] or (index == 0 and body != data):
                    raise AuthError("MOTION_PERSON_MASK_BYTES_CHANGED", 409)
                if index:
                    identifier = f"assets/person-matte-{index:03d}.png"
                    sheet_ids.append(identifier)
                    extra_assets.append(RenderAsset(identifier, "image/png", body, sheet["sha256"]))
            timeline_context = {"person_mask_timeline": {**result["timeline"], "sheets": sheet_ids}}
        material = {
            "asset_id": asset.id,
            "kind": "person_matte",
            "role": "person_matte",
            "adapter": result["adapter"],
            "sha256": result["sha256"],
            "identity_rule": "Matte from customer recording only; never invent a person.",
        }
        return replace(
            prepared,
            assets=(*prepared.assets, asset, *extra_assets),
            context={
                **prepared.context,
                **timeline_context,
                "person_mask_status": "ready",
                "available_materials": [*prepared.context.get("available_materials", []), material],
            },
        )

    @staticmethod
    def status(prepared: PreparedMotionInput, status: str) -> PreparedMotionInput:
        return replace(prepared, context={**prepared.context, "person_mask_status": status})
