"""Place an explicitly approved, silent visual edit on the composition clock."""

import base64
import hashlib
import json
from dataclasses import replace
from pathlib import Path
from uuid import UUID

from sqlalchemy import text

from app.adapters.motion_html_renderer import RenderAsset
from app.services.auth import AuthError

ASSET = "assets/approved-insert.mp4"


def insert_descriptor(data: bytes, start: int, end: int, blend: int, direction: str) -> dict:
    if not (
        12 <= len(data) <= 8 * 1024 * 1024
        and data[4:8] == b"ftyp"
        and all(type(n) is int for n in (start, end, blend))
        and 0 <= start < end <= 1800
        and 0 <= blend < end - start
        and 0 < len(direction.strip()) <= 1200
    ):
        raise AuthError("MOTION_APPROVED_INSERT_INVALID", 409)
    return {
        "asset_id": ASSET,
        "sha256": hashlib.sha256(data).hexdigest(),
        "start_frame": start,
        "end_frame": end,
        "return_blend_frames": blend,
        "direction": direction,
    }


async def restore_insert(requests, row, prepared, descriptor):
    event = UUID(descriptor["receipt_id"])
    async with requests.database.transaction(UUID(int=0), row["actor_id"]) as db:
        await requests.execution.guard(
            db, row["actor_id"], row["id"], "admin.creation_lab.storyboard.read", read_only=True
        )
        cipher = await db.scalar(
            text(
                "SELECT payload_ciphertext FROM creation_lab_trace WHERE run_id=:run AND id=:id "
                "AND stage='storyboard_recovery' AND slot='evidence'"
            ),
            {"run": row["id"], "id": event},
        )
    if not cipher:
        raise AuthError("CREATION_LAB_TRACE_EXPIRED", 410)
    receipt = requests.context.open(cipher)["value"]
    data = base64.b64decode(receipt["approved_insert_bytes"], validate=True)
    if (
        receipt["approved_insert"] != descriptor
        or hashlib.sha256(data).hexdigest() != descriptor["sha256"]
        or any(a.id == ASSET for a in prepared.assets)
    ):
        raise AuthError("MOTION_APPROVED_INSERT_CHANGED", 409)
    if descriptor["end_frame"] > (prepared.duration_ms * 30 + 999) // 1000:
        raise AuthError("MOTION_APPROVED_INSERT_INVALID", 409)
    return replace(
        prepared,
        assets=(*prepared.assets, RenderAsset(ASSET, "video/mp4", data, descriptor["sha256"])),
        context={**prepared.context, "approved_visual_insert": descriptor},
    )


def insert_scene_init(context: dict) -> str:
    spec = context.get("approved_visual_insert")
    if not spec:
        return ""
    script = (Path(__file__).resolve().parents[1] / "assets/motion_video/approved-insert.js").read_text()
    args = [ASSET, spec["start_frame"], spec["end_frame"], spec["return_blend_frames"]]
    return "\n;(" + script + ")(..." + json.dumps(args) + ");"
