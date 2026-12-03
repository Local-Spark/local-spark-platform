"""Administrative admission adapter for the productive motion orchestrator."""

from typing import Any
from uuid import UUID, uuid4, uuid5

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import Settings
from app.db.session import Database
from app.schemas.creation_lab import LabStart
from app.schemas.motion_production import MotionRequest
from app.services.auth import AuthError
from app.services.content_pieces import _event
from app.services.creation_lab_drafts import ZERO, CreationLabDrafts
from app.services.creation_lab_execution import CreationLabExecution
from app.services.creation_lab_motion_context import LabMotionContext
from app.services.motion_context import digest
from app.services.motion_requests import MotionRequestService


class LabMotionRequests(MotionRequestService):
    formats = {"reel", "story_video", "carousel_motion"}

    def minimum_budget(self) -> int:
        # plan + implement + storyboard gauntlet (replan + redo); was 2× and Café $3 runs
        # died after plan_replanned with no room for the incremental generate.
        return 4 * self.settings.motion_ai_reservation_usd_micros

    def _reel_budget_ceiling(self, requested: int) -> int:
        if self.lab_reel_budget is not None:
            return self.lab_reel_budget
        needed = self.minimum_budget()
        cap = self.settings.motion_request_budget_usd_micros
        if cap <= 0:
            return max(requested, needed)
        return min(max(requested, needed), cap)

    async def ensure_reel_budget(self, session: AsyncSession, row: Any) -> dict[str, Any]:
        """Flow v2 never hits legacy start(); lift before plan_motion's 3× admit."""
        current = dict(row)
        if current.get("parent_run_id") and current["format"] == "carousel_motion":
            return current
        lifted = self._reel_budget_ceiling(int(current["budget_usd_micros"]))
        if lifted == int(current["budget_usd_micros"]):
            return current
        await session.execute(
            text("UPDATE creation_lab_runs SET budget_usd_micros=:budget WHERE id=:run"),
            {"budget": lifted, "run": self.run_id},
        )
        current["budget_usd_micros"] = lifted
        return current

    def __init__(self, settings: Settings, database: Database, run: UUID, *, administrative: bool = True):
        from app.services.creation_lab_settings import lab_settings

        settings = lab_settings(settings) if administrative else settings
        self.lab_reel_budget = None
        if administrative and settings.creation_lab_execution_enabled:
            self.lab_reel_budget = settings.creation_lab_reel_budget_usd_micros
            overrides = {}
            if self.lab_reel_budget is not None:
                overrides["motion_request_budget_usd_micros"] = self.lab_reel_budget
            if settings.creation_lab_reel_max_corrections is not None:
                overrides["motion_max_corrections"] = settings.creation_lab_reel_max_corrections
            if overrides:
                settings = settings.model_copy(update=overrides)
        super().__init__(settings, database)
        self.run_id = run
        self.context = LabMotionContext(settings, run)
        self.execution = CreationLabExecution(settings, database)

    async def scope(self, session: AsyncSession, row: Any) -> None:
        if row["id"] != self.run_id:
            raise AuthError("CREATION_LAB_RUN_MISMATCH", 409)
        await session.execute(
            text("""SELECT set_config('app.tenant_id',:tenant,true),
          set_config('app.creation_lab_run_id',:run,true)"""),
            {"tenant": str(row["tenant_id"]), "run": str(self.run_id)},
        )

    async def admission_scope(self, session: AsyncSession, tenant: UUID, business: UUID) -> None:
        row = (
            (await session.execute(text("SELECT * FROM creation_lab_runs WHERE id=:run"), {"run": self.run_id}))
            .mappings()
            .one_or_none()
        )
        if row is None or (row["tenant_id"], row["business_id"]) != (tenant, business):
            raise AuthError("CREATION_LAB_RUN_MISMATCH", 409)
        await self.execution.guard(session, row["actor_id"], self.run_id, "admin.creation_lab.execution.admission")
        await self.scope(session, row)
        if row["flow_version"] == 2:
            from app.services.message_creation import MessageCreation

            await MessageCreation(self.settings, self.database, self.run_id).authorize(session, row)
        await session.execute(
            text("SELECT pg_advisory_xact_lock(hashtextextended(:key,48))"),
            {"key": f"visual-consent:{tenant}:{business}"},
        )

        from app.services.visual_pending_changes import VisualPendingChanges

        if await VisualPendingChanges.has_pending_in_session(session, tenant, business):
            raise AuthError("VISUAL_CHANGE_PENDING", 409)

    async def _admission(self, session: AsyncSession, tenant: UUID, business: UUID) -> None:
        await self.admission_scope(session, tenant, business)
        origin = await session.scalar(text("SELECT origin FROM creation_lab_runs WHERE id=:run"), {"run": self.run_id})
        if not self.settings.motion_execution_ready(administrative=origin == "lab"):
            raise AuthError("MOTION_EXECUTION_NOT_CONFIGURED", 409)
        if await self.gate._state(session, tenant, business) != "active":
            raise AuthError("VISUAL_AI_CONSENT_REQUIRED", 409)

    async def normalized(self, session: AsyncSession, row: Any) -> dict[str, Any]:
        ciphertext = await session.scalar(
            text("SELECT payload_ciphertext FROM creation_lab_trace WHERE id=:id AND run_id=:run"),
            {"id": row["snapshot_trace_id"], "run": self.run_id},
        )
        if not ciphertext:
            raise AuthError("CREATION_LAB_TRACE_EXPIRED", 410)
        snapshot = self.context.open(ciphertext)["value"]
        return dict(row) | {
            "operation_id": self.run_id,
            "snapshot_ciphertext": self.context.seal(snapshot),
            "source_asset_id": UUID(snapshot["request"]["source_asset_id"])
            if snapshot["request"]["source_asset_id"]
            else None,
            "max_corrections": snapshot["execution"]["max_corrections"],
        }

    async def start(self, actor: UUID, body: LabStart) -> dict[str, Any]:
        from app.services.message_creation import MessageCreation

        async with self.database.transaction(ZERO, actor) as session:
            current = await self.execution.guard(session, actor, self.run_id, "creation.start")
            common = current["flow_version"] == 2
            if not common and current["state"] == "draft":
                raise AuthError("CREATION_LAB_LEGACY_DRAFT_READ_ONLY", 409)
        if common:
            return await MessageCreation(self.settings, self.database, self.run_id).start(actor, body)
        fingerprint = digest(body.model_dump(mode="json"))
        async with self.database.transaction(ZERO, actor) as session:
            row = await self.execution.guard(session, actor, self.run_id, "admin.creation_lab.run.start")
            if row["start_hash"]:
                if row["start_hash"] != fingerprint:
                    raise AuthError("CREATION_LAB_START_CONFLICT", 409)
                return CreationLabDrafts(self.settings, self.database).present(dict(row))
            if row["state"] != "draft" or row["format"] not in self.formats:
                raise AuthError("CREATION_LAB_REEL_DRAFT_REQUIRED", 409)
            if body.source_attachment_id is None:
                raise AuthError("CREATION_LAB_VIDEO_REQUIRED", 422)
            await self.scope(session, row)
            await self._admission(session, row["tenant_id"], row["business_id"])
            row = await self.ensure_reel_budget(session, row)
            if (
                self.settings.creation_lab_budget_usd_micros
                and row["budget_usd_micros"] > self.settings.creation_lab_budget_usd_micros
            ):
                raise AuthError("CREATION_LAB_ADMIN_BUDGET_EXCEEDED", 409)
            committed = int(
                await session.scalar(
                    text(
                        "SELECT coalesce(sum(committed_usd_micros),0) FROM creation_lab_runs "
                        "WHERE actor_id=:actor AND origin='lab'"
                    ),
                    {"actor": actor},
                )
                or 0
            )
            if (
                self.settings.creation_lab_budget_usd_micros
                and self.settings.creation_lab_budget_usd_micros - committed < self.minimum_budget()
            ):
                raise AuthError("CREATION_LAB_ADMIN_BUDGET_EXCEEDED", 409)
            if row["budget_usd_micros"] < self.minimum_budget():
                raise AuthError("MOTION_BUDGET_REQUIRED", 409)
            if await session.scalar(
                text("SELECT 1 FROM creation_lab_attachments WHERE run_id=:run AND state<>'ready' LIMIT 1"),
                {"run": self.run_id},
            ):
                raise AuthError("CREATION_LAB_UPLOAD_UNRESOLVED", 409)
            snapshot = await self.build_snapshot(session, row, body)
            snapshot["execution"]["request_budget"] = row["budget_usd_micros"]
            trace = uuid5(self.run_id, "snapshot")
            await session.execute(
                text("""INSERT INTO creation_lab_trace(id,run_id,stage,slot,payload_ciphertext)
              VALUES(:id,:run,'context','evidence',:payload)"""),
                {"id": trace, "run": self.run_id, "payload": self.context.seal({"value": snapshot})},
            )
            from app.services.motion_gallery import persist_brief

            await persist_brief(session, self.run_id, snapshot, self.context.seal)
            await session.execute(
                text("""UPDATE creation_lab_runs SET state='queued',start_hash=:hash,
              snapshot_trace_id=:trace,source_fingerprint=:fingerprint WHERE id=:run"""),
                {
                    "run": self.run_id,
                    "hash": fingerprint,
                    "trace": trace,
                    "fingerprint": self.context.fingerprint(snapshot),
                },
            )
            await self.execution.event(session, self.run_id, uuid5(self.run_id, "queued"), "run.queued", trace)
            await _event(session, row["tenant_id"], row["business_id"], actor, self.run_id, "creation_lab.requested")
        return await CreationLabDrafts(self.settings, self.database).get(actor, self.run_id)

    async def build_snapshot(self, session: AsyncSession, row: Any, body: LabStart) -> dict[str, Any]:
        from app.services.message_creation import message_text

        message = message_text(self.context, row)
        from app.services.motion_photos import photo_duration_ms

        # Lab origin only: pause on storyboard frames before MP4. WhatsApp/PRD keeps direct render.
        lab_frame_gate = row.get("origin") == "lab"
        if row["format"] == "story_video" and body.source_attachment_id is None:
            raise AuthError("CREATION_LAB_VIDEO_REQUIRED", 422)
        duration = None
        pages = row.get("carousel_pages")
        if pages is not None:
            from app.services.creation_lab_carousel import page_duration_ms

            revision = row.get("carousel_revision")
            duration = (
                revision["pages"][revision["position"] - 1]["duration_ms"]
                if revision
                else pages * page_duration_ms(message)
            )
        elif body.source_attachment_id is None:
            duration = photo_duration_ms(message)
        request = MotionRequest(
            operation_id=self.run_id,
            format=row["format"],
            instruction=message,
            source_asset_id=body.source_attachment_id,
            photo_duration_ms=duration,
            carousel_pages=pages,
            carousel_page=(row.get("carousel_revision") or {}).get("position"),
        )
        if request.source_asset_id is not None:
            from app.services.motion_video_requests import planned_video_request

            request = planned_video_request(request)
            if lab_frame_gate:
                request = request.model_copy(update={"storyboard": True})
        snapshot = await self.context.capture(session, row["tenant_id"], row["business_id"], request)
        if request.source_asset_id is None:
            from app.services.motion_photos import planned_photo_request

            request = planned_photo_request(request, snapshot.get("collection_photos", []), human_review=False)
            if lab_frame_gate:
                request = request.model_copy(update={"storyboard": True})
            snapshot = await self.context.capture(session, row["tenant_id"], row["business_id"], request)
        return snapshot

    async def current(self, session: AsyncSession, row: Any, *, executor_image: str | None = None) -> None:
        await self.scope(session, row)
        await self._admission(session, row["tenant_id"], row["business_id"])
        snapshot = self.context.open(row["snapshot_ciphertext"])
        current = await self.context.capture(
            session,
            row["tenant_id"],
            row["business_id"],
            MotionRequest.model_validate(snapshot["request"]),
            previous=snapshot,
        )
        current["execution"]["request_budget"] = row["budget_usd_micros"]
        if executor_image is None and row.get("execution_event_id") == uuid5(
            self.run_id, "approved-render-duration-retry"
        ):
            saved = await session.scalar(
                text("""SELECT payload_ciphertext FROM creation_lab_trace WHERE id=:event
                AND run_id=:run AND stage='storyboard_recovery' AND slot='evidence'"""),
                {"event": row["execution_event_id"], "run": self.run_id},
            )
            executor_image = self.context.open(saved)["value"].get("executor_image") if saved else None
        if executor_image is not None:
            if current["execution"]["renderer_image"] != executor_image:
                raise AuthError("MOTION_CONTEXT_CHANGED", 409)
            # All creative inputs, assets, budgets and provider settings remain covered by the original fingerprint.
            current["execution"]["renderer_image"] = snapshot["execution"]["renderer_image"]
        if self.context.fingerprint(current) != row["source_fingerprint"]:
            raise AuthError("MOTION_CONTEXT_CHANGED", 409)

    async def locked_running(self, session: AsyncSession, row: dict[str, Any], token: UUID) -> Any:
        current = await self.execution.guard(
            session, row["actor_id"], self.run_id, "admin.creation_lab.execution.authorize"
        )
        self.execution.fence(current, token)
        normalized = await self.normalized(session, current)
        await self.current(session, normalized)
        return normalized

    async def begin(
        self, tenant: UUID, business: UUID, actor: UUID, operation: UUID, event_id: UUID
    ) -> tuple[dict[str, Any], UUID] | None:
        if operation != self.run_id or event_id != uuid5(operation, "motion.requested"):
            raise AuthError("CREATION_LAB_EVENT_MISMATCH", 409)
        async with self.database.transaction(ZERO, actor) as session:
            row = await self.execution.guard(session, actor, self.run_id, "admin.creation_lab.execution.begin")
            if (row["tenant_id"], row["business_id"]) != (tenant, business):
                raise AuthError("CREATION_LAB_EVENT_MISMATCH", 409)
            if row["state"] != "queued":
                return None
            normalized = await self.normalized(session, row)
            await self.current(session, normalized)
            token = uuid4()
            await session.execute(
                text(
                    "UPDATE creation_lab_runs SET state='running',execution_token=:token,"
                    "execution_event_id=:event WHERE id=:run"
                ),
                {"run": self.run_id, "token": token, "event": event_id},
            )
            await self.execution.event(session, self.run_id, uuid5(self.run_id, "started"), "run.started")
            return normalized, token
