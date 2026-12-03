"""Read an encrypted board once per gallery, with a small authorization recheck."""

import asyncio
import base64
from typing import Any
from uuid import UUID

from sqlalchemy import text

from app.adapters.material_media import MaterialStore
from app.services.auth import AuthError
from app.services.creation_lab_checkpoints import LabMotionStoryboards
from app.services.creation_lab_drafts import ZERO
from app.services.creation_lab_motion_requests import LabMotionRequests


async def storyboard_gallery(requests: LabMotionRequests, actor: UUID) -> dict[str, Any]:
    async def checkpoint(*, include_payload: bool) -> Any:
        async with requests.database.transaction(ZERO, actor) as session:
            await requests.execution.guard(
                session, actor, requests.run_id, "admin.creation_lab.storyboard.read", read_only=True
            )
            if include_payload:
                await session.execute(text("SET LOCAL statement_timeout = '60s'"))
            payload = ",t.payload_ciphertext" if include_payload else ""
            row = (
                (
                    await session.execute(
                        text(f"""SELECT c.trace_id,c.content_sha256,
                        t.payload_ciphertext IS NULL AS missing_payload,
                        r.trace_expires_at IS NOT NULL AND r.trace_expires_at<=clock_timestamp() AS expired
                        {payload}
                        FROM creation_lab_checkpoints c JOIN creation_lab_trace t ON t.id=c.trace_id
                        JOIN creation_lab_runs r ON r.id=c.run_id
                        WHERE c.run_id=:run AND c.stage='storyboard'"""),
                        {"run": requests.run_id},
                    )
                )
                .mappings()
                .one_or_none()
            )
            if row is None:
                raise AuthError("CREATION_LAB_CHECKPOINT_NOT_FOUND", 404)
            if row["expired"] or row["missing_payload"]:
                raise AuthError("CREATION_LAB_TRACE_EXPIRED", 410)
            return row

    original = await checkpoint(include_payload=True)
    # Fernet + JSON can be tens of MB. Never stall the API loop or hold a DB
    # transaction while decrypting the board and verifying embedded PNG bytes.
    payload = await asyncio.to_thread(requests.context.open, original["payload_ciphertext"])
    boards = LabMotionStoryboards(requests, MaterialStore(requests.settings))
    frames = []
    for manifest in payload["value"]["frames"]:
        data = await boards.read_png(manifest)
        frames.append(await asyncio.to_thread(base64.b64encode, data))
    current = await checkpoint(include_payload=False)
    if (original["trace_id"], original["content_sha256"]) != (current["trace_id"], current["content_sha256"]):
        raise AuthError("MOTION_STORYBOARD_BYTES_CHANGED", 409)
    context = payload["value"].get("context", {})
    reference = (context.get("creative_brief") or {}).get("motion_reference") or context.get("direction_reference")
    extra = {}
    if reference:
        from app.services.motion_gallery import reference_media

        video = await asyncio.to_thread(reference_media, reference, video=True)
        extra["reference"] = {
            "slug": reference["slug"],
            "mechanism": reference["mechanism"],
            "mp4": base64.b64encode(video).decode("ascii"),
        }
    return {
        **extra,
        "content_sha256": original["content_sha256"],
        "frames": [frame.decode("ascii") for frame in frames],
    }
