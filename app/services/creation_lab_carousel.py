"""Persist the complete ordered manifest inside the fenced version transaction."""

from dataclasses import dataclass
from uuid import UUID

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.services.auth import AuthError
from app.services.content_pieces import PieceArtifact


@dataclass(frozen=True)
class RenderedPage:
    operation_id: UUID
    artifact: PieceArtifact
    duration_ms: int


async def write_pages(session: AsyncSession, version: UUID, pages: tuple[RenderedPage, ...]) -> None:
    if not 3 <= len(pages) <= 5 or len({page.operation_id for page in pages}) != len(pages):
        raise AuthError("MOTION_CAROUSEL_PAGE_SET_INVALID", 409)
    if any(page.artifact.mime_type != "video/mp4" or not 5000 <= page.duration_ms <= 8000 for page in pages):
        raise AuthError("MOTION_CAROUSEL_PAGE_SET_INVALID", 409)
    await session.execute(
        text("""INSERT INTO creation_lab_version_pages
            (version_id,position,render_operation_id,object_key,sha256,size_bytes,duration_ms)
            VALUES(:version,:position,:operation,:key,:sha,:size,:duration)"""),
        [
            {
                "version": version,
                "position": position,
                "operation": page.operation_id,
                "key": page.artifact.object_key,
                "sha": page.artifact.sha256,
                "size": page.artifact.size_bytes,
                "duration": page.duration_ms,
            }
            for position, page in enumerate(pages, start=1)
        ],
    )


def page_duration_ms(message: str) -> int:
    """Use the explicitly requested page timing when present."""
    import re

    from app.services.motion_photos import photo_duration_ms

    if not re.search(r"\b\d+\s*(?:segundos?|segs?|s)\b", message, re.IGNORECASE):
        return 6000
    try:
        duration = photo_duration_ms(message)
    except AuthError as exc:
        raise AuthError("MOTION_CAROUSEL_PAGE_DURATION_REQUIRED", 409) from exc
    if not 5000 <= duration <= 8000:
        raise AuthError("MOTION_CAROUSEL_PAGE_DURATION_REQUIRED", 409)
    return duration


async def export_pages(runner, row, token, version, master_artifact):
    import hashlib
    from pathlib import Path
    from tempfile import TemporaryDirectory
    from uuid import uuid5

    from app.adapters.material_media import FetchedMedia
    from app.adapters.motion_carousel_media import export_page

    snapshot = runner.requests.context.open(row["snapshot_ciphertext"])
    sequence = snapshot["carousel_sequence"]
    duration = sequence["page_duration_ms"]
    master = await runner.store.get_video(master_artifact.object_key)
    if hashlib.sha256(master).hexdigest() != master_artifact.sha256:
        raise AuthError("MOTION_STORAGE_BYTES_CHANGED", 409)
    revision = snapshot.get("carousel_revision")
    starts = sequence["page_starts_ms"]
    positions = range(1, (len(revision["pages"]) if revision else len(starts)) + 1)
    pages = []
    with TemporaryDirectory(prefix="lab-carousel-") as directory:
        source = Path(directory) / "sequence.mp4"
        source.write_bytes(master)
        for position in positions:
            if revision and revision["position"] != position:
                old = revision["pages"][position - 1]
                data = await runner.store.get_video(old["object_key"])
                if len(data) != old["size_bytes"] or hashlib.sha256(data).hexdigest() != old["sha256"]:
                    raise AuthError("MOTION_STORAGE_BYTES_CHANGED", 409)
                operation = uuid5(version, f"reuse:{position}")
                binding = {"prior_version": revision["version"], "position": position, "sha256": old["sha256"]}
                saved = await runner.effects.read_response(row, operation)
                if saved is None:
                    await runner.effects.claim(row, token, operation, "render", binding)
                if saved is None or saved[0] == "claimed":
                    await runner.effects.received(row, token, operation, binding)
                elif saved != ("received", binding):
                    raise AuthError("MOTION_CAROUSEL_PAGE_CHANGED", 409)
                artifact = PieceArtifact(operation, old["object_key"], old["sha256"], "video/mp4", len(data))
                pages.append(RenderedPage(operation, artifact, old["duration_ms"]))
                continue
            start = starts[0 if revision else position - 1]
            operation = uuid5(version, f"page:{position}")
            binding = {"master_sha256": master_artifact.sha256, "start_ms": start, "duration_ms": duration}
            saved = await runner.effects.read_response(row, operation)
            if saved and saved[0] == "received":
                receipt = saved[1] or {}
                if any(receipt.get(k) != v for k, v in binding.items()):
                    raise AuthError("MOTION_CAROUSEL_PAGE_CHANGED", 409)
                data = await runner.store.get_video(receipt["object_key"])
                if hashlib.sha256(data).hexdigest() != receipt["sha256"]:
                    raise AuthError("MOTION_STORAGE_BYTES_CHANGED", 409)
                artifact = PieceArtifact(operation, receipt["object_key"], receipt["sha256"], "video/mp4", len(data))
                pages.append(RenderedPage(operation, artifact, duration))
                continue
            if saved is None:
                await runner.effects.claim(row, token, operation, "render", binding)
            elif saved[0] != "claimed":
                raise AuthError("MOTION_CAROUSEL_PAGE_CHANGED", 409)
            data = await export_page(source, Path(directory) / f"{position}.mp4", start, duration)
            sha = hashlib.sha256(data).hexdigest()
            key = f"motion/{row['tenant_id']}/{row['business_id']}/{row['id']}/pages/{operation}/{sha}.mp4"
            upload = uuid5(operation, "upload")
            stored = await runner.effects.read_response(row, upload)
            if stored is None:
                await runner.effects.claim(row, token, upload, "upload", {"object_key": key, "sha256": sha})
                await runner.store.put(key, FetchedMedia(data, "video/mp4", sha))
            elif stored[0] not in {"received", "claimed"}:
                raise AuthError("MOTION_CAROUSEL_PAGE_CHANGED", 409)
            if hashlib.sha256(await runner.store.get_video(key)).hexdigest() != sha:
                raise AuthError("MOTION_STORAGE_BYTES_CHANGED", 409)
            if stored is None or stored[0] == "claimed":
                await runner.effects.received(row, token, upload, {"sha256": sha, "object_key": key})
            await runner.effects.received(row, token, operation, binding | {"sha256": sha, "object_key": key})
            pages.append(RenderedPage(operation, PieceArtifact(operation, key, sha, "video/mp4", len(data)), duration))
    return tuple(pages)
