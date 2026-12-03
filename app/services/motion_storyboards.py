"""Durable board review; only owner approval can enqueue the existing Temporal path."""

import base64
import hashlib
import html
from dataclasses import replace
from typing import Any
from uuid import UUID, uuid5

from sqlalchemy import text

from app.adapters.material_media import FetchedMedia, MaterialStore
from app.adapters.motion_html_renderer import RenderAsset, RenderBundle, RenderedMotion
from app.adapters.motion_inputs import PreparedMotionInput
from app.adapters.visual_ai import VisualResult
from app.schemas.motion_production import HTMLMotionComposition, MotionConstructionPlan
from app.schemas.motion_storyboards import StoryboardDecision, StoryboardRead
from app.services.auth import AuthError
from app.services.content_pieces import _event
from app.services.motion_context import digest
from app.services.motion_effects import MotionEffects
from app.services.motion_elements import elements_hash
from app.services.motion_illustrations import MotionIllustrations, verified_preview
from app.services.motion_movement import movement_hash
from app.services.motion_payloads import MotionPayloads
from app.services.motion_plan import validate_motion_plan
from app.services.motion_protocols import MotionModelProvider, MotionRenderer
from app.services.motion_render_profile import render_profile
from app.services.motion_requests import MotionRequestService
from app.services.motion_storyboard_frames import StoryboardMoment, storyboard_moments, storyboard_upload_name
from app.services.motion_temporal import evidence_manifest
from app.services.motion_video_continuity import maybe_normalize_video_html
from app.services.motion_video_reel import render_scene_init
from app.services.visual_pending_changes import VisualPendingChanges
from app.services.visual_pending_scripts import apply_pending_script_changes
from app.services.whatsapp_materials import WhatsAppMaterialsService
from app.workflows.contracts import BusinessEvent


def require_visual_revision_round(row, visual_round):
    if visual_round >= min(2, row.get("max_corrections", 0)):
        raise AuthError("MOTION_STORYBOARD_VISUAL_REVISION_LIMIT", 409)


class MotionStoryboards:
    def __init__(self, requests: MotionRequestService, store: MaterialStore):
        self.requests, self.store = requests, store
        self.payloads = MotionPayloads(requests.context, store)

    async def _accept_composition(
        self,
        row: dict[str, Any],
        token: UUID,
        prepared: PreparedMotionInput,
        composition: HTMLMotionComposition,
        effects: MotionEffects,
        *,
        provider: MotionModelProvider | None = None,
        illustrations: MotionIllustrations | None = None,
    ) -> tuple[PreparedMotionInput, HTMLMotionComposition]:
        """Gauntlet pré-storyboard: local ≤3 + one AI replan with gap feedback → re-implement."""
        from app.services.motion_construction import (
            _record_plan_repair,
            accept_construction_plan,
            ai_replan_construction_plan,
            generate_implementation,
        )
        from app.services.motion_plan_repair import (
            MAX_LOCAL_REPAIRS,
            PlanRepairReceipt,
            classify,
            raise_repair_exhausted,
            repair_construction_plan,
            repair_enabled,
        )

        asset_ids = {asset.id for asset in prepared.assets}
        current = composition
        working = prepared
        if not repair_enabled(prepared.context):
            validate_motion_plan(composition, prepared.context, duration_ms=prepared.duration_ms, asset_ids=asset_ids)
            return prepared, composition
        row = {**row, "_prepared_context": prepared.context}
        local_repairs = 0
        receipts: list[PlanRepairReceipt] = []
        replanned = False
        while True:
            try:
                validate_motion_plan(current, working.context, duration_ms=working.duration_ms, asset_ids=asset_ids)
                return working, current
            except AuthError as exc:
                code = exc.code
                kind = classify(code)
                if kind == "fail_closed":
                    raise
                if kind == "local" and local_repairs < MAX_LOCAL_REPAIRS:
                    repaired, receipt = repair_construction_plan(current, working.context, code, asset_ids=asset_ids)
                    if repaired is not None and receipt.kind == "local":
                        if not isinstance(repaired, HTMLMotionComposition):
                            raise AuthError("MOTION_GENERATION_RESULT_INVALID", 409) from None
                        current = repaired
                        local_repairs += 1
                        receipts.append(receipt)
                        await _record_plan_repair(
                            effects,
                            row,
                            token,
                            len(receipts),
                            receipt,
                            status="repaired",
                            event_kind="effect.plan_repaired",
                            namespace="plan-repair:storyboard",
                        )
                        continue
                    receipts.append(receipt)
                else:
                    _, receipt = repair_construction_plan(current, working.context, code, asset_ids=asset_ids)
                    receipts.append(receipt)
                if provider is None or replanned:
                    await _record_plan_repair(
                        effects,
                        row,
                        token,
                        len(receipts),
                        receipts[-1],
                        status="failed",
                        event_kind="effect.plan_repair_failed",
                        namespace="plan-repair:storyboard",
                    )
                    raise_repair_exhausted(receipts)
                # Replan + one incremental implement must both fit before we pay for replan.
                reserve = effects.requests.settings.motion_ai_reservation_usd_micros
                if not await effects.capacity(row, token, 2 * reserve):
                    await _record_plan_repair(
                        effects,
                        row,
                        token,
                        len(receipts),
                        receipts[-1],
                        status="failed",
                        event_kind="effect.plan_repair_failed",
                        namespace="plan-repair:storyboard",
                    )
                    raise_repair_exhausted(receipts)
                assert provider is not None
                accepted = await ai_replan_construction_plan(
                    effects,
                    provider,
                    row,
                    token,
                    working,
                    receipts=receipts,
                    triggering_code=code,
                    namespace="plan-repair:storyboard",
                    repair_operation="generate:plan:repair:storyboard:1",
                )
                receipt_count = len(receipts)
                accepted = await accept_construction_plan(
                    effects,
                    provider,
                    row,
                    token,
                    working,
                    accepted,
                    namespace="plan-repair:storyboard:replanned",
                    allow_replan=False,
                    prior_receipts=receipts,
                    local_repairs=local_repairs,
                )
                local_repairs += len(receipts) - receipt_count
                # Maestro redo: one incremental implement, not a fresh multi-call admit.
                working, current = await generate_implementation(
                    effects, provider, row, token, working, accepted, illustrations, calls=1
                )
                replanned = True
                continue

    async def revise_storyboard(
        self,
        row,
        token,
        prepared,
        composition,
        renderer,
        effects,
        provider,
        illustrations,
        operation,
        visual_round,
        feedback,
    ):
        from app.services.motion_construction import implement_motion, implement_prepared_plan, plan_motion

        require_visual_revision_round(row, visual_round)
        reserve = effects.requests.settings.motion_ai_reservation_usd_micros
        implementation_only = bool(
            (prepared.context.get("creative_brief") or {}).get("motion_reference")
            and feedback["primary_gap"].get("repair_kind") == "implementation"
        )
        if not await effects.capacity(row, token, (2 if implementation_only else 3) * reserve):
            raise AuthError("MOTION_STORYBOARD_VISUAL_BUDGET_REQUIRED", 409)
        working = replace(prepared, context={**prepared.context, "direction_feedback": feedback})
        next_operation = uuid5(operation, "visual-revision")
        revision_row = {**row, "operation_id": next_operation}
        if implementation_only:
            packet = composition.model_dump(mode="json", exclude={"html", "scene_init"})
            packet.setdefault("illustrations", [])
            plan = MotionConstructionPlan.model_validate(packet)
            if "implementation_materials" in working.context:
                from app.services.motion_materials import restore_implementation_previews

                working = restore_implementation_previews(plan, working)
            working, corrected = await implement_prepared_plan(
                effects, provider, revision_row, token, working, plan, base_composition=composition
            )
        else:
            if prepared.context.get("video_audio_edl"):
                from app.services.motion_direction_loop import direction_replan_input

                working = direction_replan_input(prepared, feedback)
            plan = await plan_motion(effects, provider, revision_row, token, working)
            working, corrected = await implement_motion(
                effects, provider, revision_row, token, working, plan, illustrations
            )
        return await self.capture(
            row,
            token,
            working,
            corrected,
            renderer,
            effects,
            provider=provider,
            illustrations=illustrations,
            capture_id=next_operation,
            visual_round=visual_round + 1,
        )

    async def capture(
        self,
        row: dict[str, Any],
        token: UUID,
        prepared: PreparedMotionInput,
        composition: HTMLMotionComposition,
        renderer: MotionRenderer,
        effects: MotionEffects,
        *,
        provider: MotionModelProvider | None = None,
        illustrations: MotionIllustrations | None = None,
        capture_id: UUID | None = None,
        visual_round: int = 0,
    ) -> None:
        assert composition.motion_plan is not None
        prepared, composition = await self._accept_composition(
            row, token, prepared, composition, effects, provider=provider, illustrations=illustrations
        )
        assert composition.motion_plan is not None
        moments = storyboard_moments(composition, prepared.context)
        if composition.audio.model_dump(mode="json") != prepared.audio:
            raise AuthError("MOTION_ORIGINAL_AUDIO_CHANGED", 409)
        operation = capture_id or uuid5(row["operation_id"], "storyboard:0")
        plan_data = composition.motion_plan.model_dump(mode="json") if composition.motion_plan is not None else None
        chrome = maybe_normalize_video_html(composition.html, plan_data, prepared.context)
        if chrome != composition.html:
            composition = composition.model_copy(update={"html": chrome})
        scene_init = render_scene_init(composition, prepared.context)
        bundle = RenderBundle(
            composition.html,
            scene_init,
            prepared.assets,
            prepared.audio,
            **render_profile(prepared.context, prepared.duration_ms),
            sample_times_ms=tuple(int(m["requested_ms"]) for m in moments),
            movement_runtime_sha256=movement_hash(prepared.context),
            element_runtime_sha256=elements_hash(prepared.context),
            frames_only=True,
        )
        signed = {
            "purpose": "storyboard",
            **({"visual_round": visual_round} if row.get("origin") == "lab" else {}),
            **({"recovery_context": prepared.context} if row.get("origin") == "lab" else {}),
            **({"executed_scene_init_sha256": digest(scene_init)} if scene_init != composition.scene_init else {}),
            "composition": composition.model_dump(mode="json"),
            "moments": moments,
            "assets": [{"id": a.id, "sha256": a.sha256} for a in prepared.assets],
            "movement_runtime_sha256": bundle.movement_runtime_sha256,
            "element_runtime_sha256": bundle.element_runtime_sha256,
        }
        await effects.claim(row, token, operation, "render", signed)
        rendered = await renderer.render(bundle, operation_id=operation)
        self.validate_frames(rendered, moments)
        await effects.received(
            row,
            token,
            operation,
            {
                "diagnostics": rendered.diagnostics,
                "frames": [{"ms": f.ms, "sha256": f.sha256} for f in rendered.evidence],
            },
        )
        if prepared.context.get("design_system_contract", {}).get("storyboard_visual_gate"):
            from app.services.motion_storyboard_review import review_storyboard

            if provider is None:
                raise AuthError("MOTION_STORYBOARD_REVIEW_PROVIDER_REQUIRED", 409)
            from app.services.motion_storyboard_recapture import VerifiedRecaptureRenderer

            recapture = None
            if isinstance(renderer, VerifiedRecaptureRenderer):
                recapture = {
                    "matching_frames": renderer.expected,
                    "independent_browser_captures": 2,
                    "sample_order": "chronological",
                    "composition_sha256": digest(composition.model_dump(mode="json")),
                }
            from app.services.motion_cut_evidence import supplement_cut_frames
            review_frames = await supplement_cut_frames(
                row, token, prepared, composition, rendered, effects,
                renderer.renderer if isinstance(renderer, VerifiedRecaptureRenderer) else renderer, operation
            )
            feedback = await review_storyboard(
                row, token, prepared, composition, review_frames, effects, provider, operation,
                recapture_evidence=recapture,
            )
            if feedback is not None:
                return await self.revise_storyboard(
                    row,
                    token,
                    prepared,
                    composition,
                    renderer.renderer if isinstance(renderer, VerifiedRecaptureRenderer) else renderer,
                    effects,
                    provider,
                    illustrations,
                    operation,
                    visual_round,
                    feedback,
                )
        await self.persist_reviewed_frames(
            row, token, prepared, composition, effects, operation, visual_round, moments, rendered
        )

    async def persist_reviewed_frames(
        self, row, token, prepared, composition, effects, operation, visual_round, moments, rendered
    ):
        if getattr(self.store, "single_attempt_put", False) is not True:
            raise AuthError("MOTION_STORAGE_SINGLE_ATTEMPT_REQUIRED", 409)
        frames = []
        for moment, frame in zip(moments, rendered.evidence, strict=True):
            upload_name = storyboard_upload_name(moment)
            upload = uuid5(operation, upload_name)
            key = f"motion/{row['tenant_id']}/{row['business_id']}/{row['id']}/storyboard/{upload}.png"
            manifest = {
                **moment,
                "at_ms": frame.ms,
                "sha256": frame.sha256,
                "object_key": key,
                "size_bytes": len(frame.png),
            }
            frames.append(await self.persist_frame(row, token, upload, manifest, frame.png, effects))
        illustrated = {item.asset_id for item in composition.illustrations}
        art = []
        for asset in prepared.assets:
            if asset.id in illustrated:
                art_operation = uuid5(row["operation_id"], "illustration:" + asset.id)
                art.append(
                    {
                        "asset_id": asset.id,
                        "sha256": asset.sha256,
                        "size_bytes": len(asset.data),
                        "object_key": (
                            f"motion/{row['tenant_id']}/{row['business_id']}/{row['id']}/"
                            f"illustrations/{art_operation}.png"
                        ),
                    }
                )
        assert composition.motion_plan is not None
        payload = {
            "composition": composition.model_dump(mode="json"),
            "context": prepared.context,
            "frames": frames,
            **({"visual_corrections": visual_round} if visual_round else {}),
            "illustrations": art,
            "source_fingerprint": row["source_fingerprint"],
            **(
                {
                    "baseline_evidence": [
                        {"ms": f.ms, "sha256": f.sha256, "png": base64.b64encode(f.png).decode()}
                        for f in prepared.baseline_frames
                    ]
                }
                if prepared.baseline_frames
                else {}
            ),
            **(
                {
                    "asset_hashes": [{"id": a.id, "sha256": a.sha256} for a in prepared.assets],
                    "runtime_hashes": [movement_hash(prepared.context), elements_hash(prepared.context)],
                    "temporal_preview": evidence_manifest(
                        composition,
                        rendered.evidence,
                        "current",
                        prepared.context["creative_contract"]["temporal_review"],
                    ),
                    "omitted_scene_cards": [
                        scene.id
                        for scene in composition.motion_plan.scenes
                        if scene.keyframe_ms is not None
                        and scene.keyframe_ms * 30 // 1000 not in {moment["frame_index"] for moment in moments}
                    ],
                }
                if any("event_id" in moment for moment in moments)
                else {}
            ),
        }
        sha = digest(payload)
        ciphertext = await effects.persist_payload(row, token, operation, "board", payload)
        await self.persist_board(row, token, operation, sha, ciphertext)

    async def persist_frame(
        self,
        row: dict[str, Any],
        token: UUID,
        operation: UUID,
        manifest: dict[str, Any],
        data: bytes,
        effects: MotionEffects,
    ) -> dict[str, Any]:
        await effects.claim(row, token, operation, "upload", manifest)
        await self.store.put(manifest["object_key"], FetchedMedia(data, "image/png", manifest["sha256"]))
        await self.read_png(manifest)
        await effects.received(row, token, operation, manifest)
        return manifest

    async def persist_board(self, row: dict[str, Any], token: UUID, operation: UUID, sha: str, ciphertext: str) -> None:
        """Persist only after productive sampling, rendering and byte validation."""
        async with self.requests.database.transaction(row["tenant_id"], row["actor_id"]) as session:
            await self.requests.locked_running(session, row, token)
            await session.execute(
                text("""INSERT INTO motion_storyboards
              (tenant_id,business_id,request_id,version_id,content_sha256,payload_ciphertext,state)
              VALUES(:tenant,:business,:id,:version,:sha,:payload,'awaiting_approval')"""),
                {
                    "tenant": row["tenant_id"],
                    "business": row["business_id"],
                    "id": row["id"],
                    "version": operation,
                    "sha": sha,
                    "payload": ciphertext,
                },
            )
            await _event(
                session,
                row["tenant_id"],
                row["business_id"],
                row["actor_id"],
                row["operation_id"],
                "motion.storyboard_ready",
            )

    @staticmethod
    def validate_frames(rendered: RenderedMotion, moments: tuple[StoryboardMoment, ...]) -> None:
        if (
            rendered.mp4
            or rendered.diagnostics.get("evidence_source") != "browser_keyframes"
            or len(rendered.evidence) != len(moments)
        ):
            raise AuthError("MOTION_STORYBOARD_FRAMES_INVALID", 409)
        total = 0
        for frame, moment in zip(rendered.evidence, moments, strict=True):
            total += len(frame.png)
            if (
                frame.frame_index != moment["frame_index"]
                or frame.ms != round(frame.frame_index * 1000 / 30)
                or not frame.png.startswith(b"\x89PNG\r\n\x1a\n")
                or not 8 <= len(frame.png) <= 8 * 1024 * 1024
                or hashlib.sha256(frame.png).hexdigest() != frame.sha256
                or total > 128 * 1024 * 1024
            ):
                raise AuthError("MOTION_STORYBOARD_FRAMES_INVALID", 409)

    @staticmethod
    async def board(session: Any, tenant: UUID, business: UUID, request_id: UUID) -> Any:
        row = (
            (
                await session.execute(
                    text("""SELECT * FROM motion_storyboards
          WHERE tenant_id=:tenant AND business_id=:business AND request_id=:id FOR UPDATE"""),
                    {"tenant": tenant, "business": business, "id": request_id},
                )
            )
            .mappings()
            .one_or_none()
        )
        if row is None:
            raise AuthError("MOTION_STORYBOARD_NOT_FOUND", 404)
        return row

    async def read_png(self, manifest: dict[str, Any]) -> bytes:
        data = await self.store.get_image(manifest["object_key"])
        if len(data) != manifest["size_bytes"] or hashlib.sha256(data).hexdigest() != manifest["sha256"]:
            raise AuthError("MOTION_STORYBOARD_BYTES_CHANGED", 409)
        return data

    async def load(
        self, tenant: UUID, business: UUID, actor: UUID, request_id: UUID
    ) -> tuple[Any, Any, dict[str, Any]]:
        async with self.requests.database.transaction(tenant, actor) as session:
            await WhatsAppMaterialsService._require_owner(session, tenant, business, actor)
            row = dict(await self.requests.row(session, tenant, business, request_id))
            board = dict(await self.board(session, tenant, business, request_id))
        payload = await self.payloads.open(row, board["payload_ciphertext"])
        if digest(payload) != board["content_sha256"]:
            raise AuthError("MOTION_STORYBOARD_BYTES_CHANGED", 409)
        return row, board, payload

    @staticmethod
    def present(board: Any, payload: dict[str, Any]) -> StoryboardRead:
        return StoryboardRead.model_validate(
            {
                "version_id": board["version_id"],
                "content_sha256": board["content_sha256"],
                "state": board["state"],
                "frames": [
                    {key: f[key] for key in ("scene_id", "message", "at_ms", "sha256")} for f in payload["frames"]
                ],
            }
        )

    async def gallery(self, tenant: UUID, business: UUID, actor: UUID, request_id: UUID) -> str:
        _, board, payload = await self.load(tenant, business, actor, request_id)
        labels = {
            "awaiting_approval": "Aguardando sua avaliação",
            "approved": "Composição aprovada",
            "rejected": "Composição não aprovada",
            "rendering": "Produção do vídeo iniciada",
        }
        cards: list[str] = []
        for frame in payload["frames"]:
            png = await self.read_png(frame)
            cards.append(
                '<figure><img alt="Quadro da cena" src="data:image/png;base64,' + base64.b64encode(png).decode() + '">'
                "<figcaption>"
                + html.escape(str(frame["message"]))
                + " · "
                + str(frame["at_ms"] / 1000)
                + " s"
                + (" · " + html.escape(str(frame["event_id"])) if "event_id" in frame else "")
                + "</figcaption></figure>"
            )
        preview = payload.get("temporal_preview")
        baseline_cards = []
        for frame in payload.get("baseline_evidence", []):
            png = base64.b64decode(frame["png"], validate=True)
            if hashlib.sha256(png).hexdigest() != frame["sha256"] or not png.startswith(b"\x89PNG\r\n\x1a\n"):
                raise AuthError("MOTION_EVOLUTION_EVIDENCE_INVALID", 409)
            baseline_cards.append(
                '<figure><img alt="Peça de referência" src="data:image/png;base64,'
                + base64.b64encode(png).decode()
                + '"><figcaption>Base · '
                + html.escape(str(frame["ms"] / 1000))
                + " s</figcaption></figure>"
            )
        comparison = (
            "<section><h2>Peça de referência</h2><p>Compare a mesma ação nas duas versões. "
            "Os instantes podem ser diferentes. Estes quadros não comprovam movimento ou som.</p><main>"
            + "".join(baseline_cards)
            + "</main></section><h2>Proposta atual</h2>"
            if baseline_cards
            else ""
        )
        coverage = (
            "<p>Prévia amostrada: "
            + str(preview["omitted_events"])
            + " eventos e "
            + str(preview["omitted_transitions"])
            + " passagens não selecionados; "
            + str(preview["incomplete_events"])
            + " sequências incompletas. "
            + str(len(payload.get("omitted_scene_cards", [])))
            + " quadros principais de cena omitidos. "
            + "Cenas sem janela: "
            + html.escape(", ".join(preview["uncovered_scene_ids"]) or "nenhuma")
            + ". "
            "Quadros não demonstram movimento contínuo nem áudio.</p>"
            if preview
            else ""
        )
        return (
            '<!doctype html><html lang="pt-BR"><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width">'
            "<title>Composição das cenas</title><style>"
            "body{font:18px system-ui;background:#151515;color:#eee;margin:24px}"
            "main{display:flex;gap:24px;flex-wrap:wrap}figure{margin:0;width:min(360px,100%)}img{width:100%}"
            "figcaption{padding:12px 0}code{overflow-wrap:anywhere}</style><h1>Composição das cenas</h1>"
            "<p>Confira leitura, imagens, identidade e composição. Movimento e áudio serão avaliados no vídeo.</p>"
            + coverage
            + comparison
            + "<p>"
            + html.escape(labels[str(board["state"])])
            + '</p><main data-version="'
            + str(board["version_id"])
            + '" data-content-sha="'
            + str(board["content_sha256"])
            + '">'
            + "".join(cards)
            + "</main></html>"
        )

    async def decide(
        self, tenant: UUID, business: UUID, actor: UUID, request_id: UUID, body: StoryboardDecision
    ) -> dict[str, str]:
        fingerprint = digest(body.model_dump(mode="json"))
        async with self.requests.database.transaction(tenant, actor) as session:
            await self.requests.gate._lock(session, tenant, business, actor)
            row = await self.requests.row(session, tenant, business, request_id)
            board = await self.board(session, tenant, business, request_id)
            if row["actor_id"] != actor:
                raise AuthError("MOTION_OWNER_CHANGED", 409)
            if board["decision_operation_id"] == body.operation_id:
                if board["decision_hash"] != fingerprint:
                    raise AuthError("MOTION_OPERATION_CONFLICT", 409)
                return {"state": board["state"]}
            if (
                board["state"] != "awaiting_approval"
                or board["version_id"] != body.version_id
                or board["content_sha256"] != body.content_sha256
            ):
                raise AuthError("MOTION_STORYBOARD_VERSION_CONFLICT", 409)
            if row["state"] != "running":
                raise AuthError("MOTION_EXECUTION_FENCED", 409)
            if body.decision == "approve":
                await self.requests._admission(session, tenant, business)
                await self.requests.current(session, row)
            state = "approved" if body.decision == "approve" else "rejected"
            await session.execute(
                text("""UPDATE motion_storyboards SET state=:state,decision_operation_id=:operation,
              decision_hash=:hash,feedback_ciphertext=:feedback,decided_at=clock_timestamp()
              WHERE tenant_id=:tenant AND business_id=:business AND request_id=:id"""),
                {
                    "tenant": tenant,
                    "business": business,
                    "id": request_id,
                    "state": state,
                    "operation": body.operation_id,
                    "hash": fingerprint,
                    "feedback": self.requests.context.seal({"feedback": body.feedback}),
                },
            )
            await _event(session, tenant, business, actor, body.operation_id, "motion.storyboard_decided")
            if body.decision == "approve":
                await _event(session, tenant, business, actor, row["operation_id"], "motion.storyboard_approved")
            else:
                await session.execute(
                    text("""UPDATE motion_requests SET state='failed',
                  failure_code='MOTION_STORYBOARD_REJECTED',finished_at=clock_timestamp()
                  WHERE tenant_id=:tenant AND business_id=:business AND id=:id"""),
                    {"tenant": tenant, "business": business, "id": request_id},
                )
                await _event(session, tenant, business, actor, row["operation_id"], "motion.failed")
                gate = self.requests.gate
                await gate.finish_withdrawal_if_idle(
                    session, tenant, business, actor, await gate._state(session, tenant, business)
                )
                await VisualPendingChanges.apply_pending_in_session(session, tenant, business)
        if body.decision == "reject":
            await apply_pending_script_changes(self.requests.settings, self.requests.database, tenant, business, actor)
        return {"state": state}

    async def begin_resume(self, event: BusinessEvent) -> tuple[dict[str, Any], UUID, dict[str, Any]] | None:
        tenant, business, actor, operation = map(
            UUID, (event.tenant_id, event.business_id, event.actor_id, event.operation_id)
        )
        request_id = uuid5(operation, f"motion-request:{tenant}:{business}")
        async with self.requests.database.transaction(tenant, actor) as session:
            await self.requests.gate._lock(session, tenant, business, actor)
            row = dict(await self.requests.row(session, tenant, business, request_id))
            board = dict(await self.board(session, tenant, business, request_id))
            valid = await session.scalar(
                text("""SELECT 1 FROM outbox_events WHERE tenant_id=:tenant AND id=:event
              AND event_type='motion.storyboard_approved' AND payload->>'business_id'=:business
              AND payload->>'actor_id'=:actor AND payload->>'operation_id'=:operation"""),
                {
                    "tenant": tenant,
                    "event": UUID(event.event_id),
                    "business": str(business),
                    "actor": str(actor),
                    "operation": str(operation),
                },
            )
            if (
                UUID(event.event_id) != uuid5(operation, "motion.storyboard_approved")
                or not valid
                or row["actor_id"] != actor
            ):
                raise AuthError("MOTION_EVENT_MISMATCH", 409)
            if board["state"] != "approved" or row["state"] != "running":
                return None
            # Fence duplicate relay/activity deliveries before reading files or executing a render.
            await session.execute(
                text("""UPDATE motion_storyboards SET state='rendering'
              WHERE tenant_id=:tenant AND business_id=:business AND request_id=:id"""),
                {"tenant": tenant, "business": business, "id": request_id},
            )
        return row, row["execution_token"], board

    async def restore(
        self, row: dict[str, Any], board: dict[str, Any], prepared: PreparedMotionInput
    ) -> tuple[PreparedMotionInput, HTMLMotionComposition]:
        payload = await self.payloads.open(row, board["payload_ciphertext"])
        if digest(payload) != board["content_sha256"] or payload["source_fingerprint"] != row["source_fingerprint"]:
            raise AuthError("MOTION_STORYBOARD_BYTES_CHANGED", 409)
        if "asset_hashes" in payload:
            expected = payload["asset_hashes"]
            current = {asset.id: hashlib.sha256(asset.data).hexdigest() for asset in prepared.assets}
            for art in payload["illustrations"]:
                current.setdefault(art["asset_id"], art["sha256"])
            if (
                {item["id"]: item["sha256"] for item in expected} != current
                or payload["runtime_hashes"] != [movement_hash(prepared.context), elements_hash(prepared.context)]
                or payload["context"].get("request", {}).get("scene_direction")
                != prepared.context.get("request", {}).get("scene_direction")
            ):
                raise AuthError("MOTION_STORYBOARD_BYTES_CHANGED", 409)
        composition = HTMLMotionComposition.model_validate(payload["composition"])
        assets, previews = list(prepared.assets), list(prepared.asset_previews)
        for art in payload["illustrations"]:
            data = await self.read_png(art)
            preview = verified_preview(VisualResult(data, "image/png", art["sha256"], 1024, 1024, None, None))
            assets.append(RenderAsset(art["asset_id"], "image/png", data, art["sha256"]))
            previews.append((art["asset_id"], preview))
        from app.services.motion_sound_library import apply_planned_sound

        restored = replace(prepared, context=payload["context"], assets=tuple(assets), asset_previews=tuple(previews))
        restored = apply_planned_sound(restored, composition)
        if restored.context.get("authorized_soundtrack") != payload["context"].get("authorized_soundtrack"):
            raise AuthError("MOTION_STORYBOARD_BYTES_CHANGED", 409)
        return restored, composition
