"""Dispatch authenticated private events into the productive motion stages."""

from dataclasses import replace
from uuid import UUID, uuid5

from sqlalchemy import text

from app.core.config import Settings
from app.db.session import Database
from app.services.auth import AuthError
from app.services.creation_lab_drafts import ZERO
from app.services.creation_lab_images import LabImageRequests, LabImageRunner
from app.services.creation_lab_motion_output import LabMotionOrchestrator
from app.services.creation_lab_motion_requests import LabMotionRequests
from app.services.creation_lab_motion_resume import is_final_render_retry, recovery_event, resume_storyboard
from app.services.motion_runtime import build_motion_runner
from app.workflows.contracts import BusinessEvent


class CreationLabRunner:
    def __init__(self, settings: Settings, database: Database):
        self.settings, self.database = settings, database

    async def run(self, event: BusinessEvent) -> str:
        run, actor = UUID(event.operation_id), UUID(event.actor_id)
        requests = LabMotionRequests(self.settings, self.database, run)
        async with self.database.transaction(ZERO, actor) as session:
            row = await requests.execution.guard(session, actor, run, "admin.creation_lab.execution.dispatch")
            if str(row["tenant_id"]) != event.tenant_id or str(row["business_id"]) != event.business_id:
                raise AuthError("CREATION_LAB_EVENT_MISMATCH", 409)
            await requests.scope(session, row)
            kind = await session.scalar(
                text("""SELECT event_type FROM outbox_events WHERE id=:event AND tenant_id=:tenant
              AND payload->>'actor_id'=:actor AND payload->>'business_id'=:business
              AND payload->>'operation_id'=:run"""),
                {
                    "event": UUID(event.event_id),
                    "tenant": row["tenant_id"],
                    "actor": str(actor),
                    "business": event.business_id,
                    "run": str(run),
                },
            )
            recovering = await recovery_event(session, run, UUID(event.event_id), kind)
            if kind not in {
                "creation_lab.requested",
                "creation_lab.plan_approved",
                "creation_lab.render_approved",
                "creation_lab.storyboard_approved",
                "creation_lab.catalog_approved",
                "creation_lab.editorial_approved",
            } or (not recovering and UUID(event.event_id) != uuid5(run, kind)):
                raise AuthError("CREATION_LAB_EVENT_MISMATCH", 409)
            if (
                kind == "creation_lab.requested"
                and row["state"] == "queued"
                and row["execution_event_id"] not in (None, UUID(event.event_id))
            ):
                return "already_claimed"
            format = row["format"]
        if not recovering and row["flow_version"] == 2 and kind == "creation_lab.requested":
            from app.services.message_creation import MessageCreation

            return await MessageCreation(self.settings, self.database, run).execute(event)
        translated = replace(event, event_id=str(uuid5(run, kind.replace("creation_lab.", "motion."))))
        if format in {"photo", "story"}:
            if kind not in {
                "creation_lab.requested",
                "creation_lab.catalog_approved",
                "creation_lab.editorial_approved",
            }:
                raise AuthError("CREATION_LAB_EVENT_MISMATCH", 409)
            return await LabImageRunner(LabImageRequests(self.settings, self.database, run)).run(
                translated, kind.split(".")[1]
            )
        if kind not in {
            "creation_lab.requested",
            "creation_lab.plan_approved",
            "creation_lab.render_approved",
            "creation_lab.storyboard_approved",
        }:
            raise AuthError("CREATION_LAB_EVENT_MISMATCH", 409)
        productive = build_motion_runner(
            requests.settings, self.database, self.database, requests=requests, administrative=True
        )
        runner = LabMotionOrchestrator(productive, run)
        if recovering and is_final_render_retry(run, UUID(event.event_id)):
            return await runner.resume(event)
        if recovering:
            return await resume_storyboard(runner, event)
        return await runner.run(translated)

    async def fail(self, event: BusinessEvent) -> None:
        requests = LabMotionRequests(self.settings, self.database, UUID(event.operation_id))
        async with self.database.transaction(ZERO, UUID(event.actor_id)) as session:
            row = await requests.execution.guard(
                session, UUID(event.actor_id), requests.run_id, "admin.creation_lab.execution.failure"
            )
            if str(row["tenant_id"]) != event.tenant_id or str(row["business_id"]) != event.business_id:
                raise AuthError("CREATION_LAB_EVENT_MISMATCH", 409)
            await requests.scope(session, row)
            kind = await session.scalar(
                text(
                    "SELECT event_type FROM outbox_events WHERE id=:id AND tenant_id=:tenant "
                    "AND payload->>'operation_id'=:run AND payload->>'actor_id'=:actor"
                ),
                {
                    "id": UUID(event.event_id),
                    "tenant": row["tenant_id"],
                    "run": str(requests.run_id),
                    "actor": event.actor_id,
                },
            )
            recovering = await recovery_event(session, requests.run_id, UUID(event.event_id), kind)
            if (
                not kind
                or not kind.startswith("creation_lab.")
                or (not recovering and UUID(event.event_id) != uuid5(requests.run_id, kind))
            ):
                raise AuthError("CREATION_LAB_EVENT_MISMATCH", 409)
            owns_stage = row["execution_event_id"] == uuid5(requests.run_id, kind.replace("creation_lab.", "motion."))
            if recovering:
                owns_stage = row["execution_event_id"] == UUID(event.event_id)
            if row["finished_at"] is None and (
                (
                    row["state"] == "queued"
                    and kind == "creation_lab.requested"
                    and (row["execution_event_id"] is None or owns_stage)
                )
                or (row["state"] == "running" and owns_stage)
            ):
                await requests.execution.finish_locked(session, row, "failed", "CREATION_LAB_EXECUTION_INTERRUPTED")
