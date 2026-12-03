"""Private material readers for the productive motion snapshot builder."""

from datetime import UTC, datetime
from typing import Any
from uuid import UUID

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import Settings
from app.services.auth import AuthError
from app.services.motion_context import MotionContext
from app.services.reference_generation_context import ReferenceGenerationSnapshot, read_generation_snapshot


class LabMotionContext(MotionContext):
    def __init__(self, settings: Settings, run: UUID):
        super().__init__(settings)
        self.run_id = run

    def lock_default_photos(self) -> bool:
        return False

    async def source(self, session: AsyncSession, tenant: UUID, business: UUID, identifier: UUID) -> Any:
        return (
            (
                await session.execute(
                    text("""SELECT a.id,a.kind,a.object_key,a.mime_type,
          a.byte_size AS size_bytes,a.sha256 FROM creation_lab_attachments a
          JOIN creation_lab_runs r ON r.id=a.run_id
          WHERE r.id=:run AND r.tenant_id=:tenant AND r.business_id=:business AND a.id=:id
          AND a.active AND a.state='ready' AND a.rights_confirmed AND a.kind='video' AND a.mime_type='video/mp4'"""),
                    {"run": self.run_id, "tenant": tenant, "business": business, "id": identifier},
                )
            )
            .mappings()
            .one_or_none()
        )

    async def photo(self, session: AsyncSession, tenant: UUID, business: UUID, identifier: UUID) -> Any:
        # SELECT-only administrative scope: a row-lock would require customer UPDATE privileges.
        photo = (
            (
                await session.execute(
                    text("""SELECT id,version,title,item_id,space_kind,object_key,mime_type,size_bytes,sha256
          FROM business_collection_photos WHERE tenant_id=:tenant AND business_id=:business AND id=:id
          AND state='ready' AND status='active' AND rights_scope='business_collection_confirmed'
          AND delete_owner IS NULL AND delete_lease_until IS NULL"""),
                    {"tenant": tenant, "business": business, "id": identifier},
                )
            )
            .mappings()
            .one_or_none()
        )
        if photo is None:
            raise AuthError("CREATION_LAB_COLLECTION_CHANGED", 409)
        return photo

    async def references(self, session: AsyncSession, business: UUID) -> ReferenceGenerationSnapshot:
        origin = await session.scalar(text("SELECT origin FROM creation_lab_runs WHERE id=:run"), {"run": self.run_id})
        if origin == "whatsapp":
            from app.services.reference_generation_context import capture_generation_context

            return await capture_generation_context(session, business)
        return read_generation_snapshot(
            await session.scalar(text("SELECT creation_lab_reference_context(:business)"), {"business": business})
        )

    async def capture(self, session, tenant, business, request, *, previous=None):
        snapshot = await super().capture(session, tenant, business, request, previous=previous)
        rows = (
            (
                await session.execute(
                    text("""SELECT id,kind,object_key,mime_type,byte_size,sha256,name_ciphertext
          FROM creation_lab_attachments WHERE run_id=:run AND active
          AND (CAST(:source AS uuid) IS NULL OR id<>:source) AND kind<>'audio'
          AND state='ready' AND rights_confirmed ORDER BY id"""),
                    {"run": self.run_id, "source": request.source_asset_id},
                )
            )
            .mappings()
            .all()
        )
        if len(rows) > 4:
            raise AuthError("MOTION_COLLECTION_PHOTO_LIMIT", 409)
        # Explicit message attachments take precedence within the existing limit.
        photos = list(snapshot.get("collection_photos", []))[: 4 - len(rows)]
        for row in rows:
            if row["kind"] != "image" or row["mime_type"] not in {"image/png", "image/jpeg"}:
                raise AuthError("CREATION_LAB_REEL_MATERIAL_TYPE_UNSUPPORTED", 409)
            photos.append(
                {
                    "id": str(row["id"]),
                    "version": 1,
                    "title": self.open(row["name_ciphertext"])["name"],
                    "item_id": None,
                    "space_kind": None,
                    "object_key": row["object_key"],
                    "mime_type": row["mime_type"],
                    "size_bytes": row["byte_size"],
                    "sha256": row["sha256"],
                    "origin": "creation_lab_upload",
                }
            )
        if len(photos) > 4:
            raise AuthError("MOTION_COLLECTION_PHOTO_LIMIT", 409)
        if not photos and request.source_asset_id is None:
            raise AuthError("MOTION_PHOTOS_REQUIRED", 409)
        if photos:
            snapshot["collection_photos"] = photos
        from app.services.motion_gallery import capture_brief

        if request.source_asset_id is not None:
            previous_archetype = None
            if previous is None:
                ciphertext = await session.scalar(
                    text("""SELECT t.payload_ciphertext FROM creation_lab_runs r
                      JOIN creation_lab_trace t ON t.id=r.snapshot_trace_id AND t.run_id=r.id
                      WHERE r.tenant_id=:tenant AND r.business_id=:business AND r.id<>:run
                      AND r.created_at<(SELECT created_at FROM creation_lab_runs WHERE id=:run)
                      ORDER BY r.created_at DESC,r.id DESC LIMIT 1"""),
                    {"tenant": tenant, "business": business, "run": self.run_id},
                )
                if ciphertext:
                    prior = self.open(ciphertext)["value"].get("creative_brief")
                    if prior:
                        previous_archetype = prior["envelope"]["hook_archetype"]
            snapshot.update(
                capture_brief(
                    snapshot,
                    str(self.run_id),
                    datetime.now(UTC).isoformat(),
                    previous,
                    previous_archetype=previous_archetype,
                )
            )
        if request.carousel_pages:
            timed_pages = 1 if request.carousel_page else request.carousel_pages
            duration = request.photo_duration_ms // timed_pages
            if request.carousel_page:
                receipt = await session.scalar(
                    text("""SELECT payload_ciphertext FROM creation_lab_trace
                    WHERE run_id=:run AND stage='continuation' AND slot='evidence'"""),
                    {"run": self.run_id},
                )
                revision = self.open(receipt)["value"]["carousel_revision"] if receipt else None
                if (
                    not revision
                    or revision["position"] != request.carousel_page
                    or len(revision["pages"]) != request.carousel_pages
                ):
                    raise AuthError("CREATION_LAB_RESULT_CHANGED", 409)
                snapshot["carousel_revision"] = revision
            snapshot["carousel_sequence"] = {
                "page_count": request.carousel_pages,
                "page_duration_ms": duration,
                "page_starts_ms": [i * duration for i in range(timed_pages)],
                "direction": "Componha para 1080 × 1350 (4:5). Em cada início de página, abra uma cena. "
                "Feche o loop e a leitura antes do próximo limite. Cada página deve funcionar isoladamente. "
                "Planeje um mecanismo observável inspirado na referência e use o kit em toda a sequência.",
            }
            if request.carousel_page:
                snapshot["carousel_sequence"]["direction"] += (
                    f" Ajuste somente a página {request.carousel_page} de {request.carousel_pages}. "
                    "Todo o relógio desta composição pertence a essa única página. Preserve sua função na sequência."
                )
        return snapshot
