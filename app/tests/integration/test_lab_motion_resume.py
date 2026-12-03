"""A recovered stage enqueues once and competing or conflicting requests are fenced."""

import base64
import json
from uuid import uuid4, uuid5

import pytest
from cryptography.fernet import Fernet
from pydantic import SecretStr
from sqlalchemy import text

from app.services.auth import AuthError
from app.services.creation_lab_motion_requests import LabMotionRequests
from app.services.creation_lab_motion_resume import request_resume
from app.services.motion_context import digest

pytestmark = pytest.mark.integration


@pytest.mark.parametrize(
    "state",
    [
        "received",
        "claimed",
        "render_retry",
        "operator_revision",
        "second_revision",
        "approved_insert",
        "replaced_insert",
        "final_retry",
        "pending_insert",
        "resample",
        "uncertain",
        "quota",
        "crop_revision",
        "review_stream",
        "review_credit",
        "saved_feedback",
    ],
)
async def test_lab_resume_requires_a_received_stage_or_failed_local_render_and_deduplicates_dispatch(
    admin, database, seeded, settings, monkeypatch, state
):
    actor, business, run, operation = seeded["a1"], uuid4(), uuid4(), uuid4()
    if state == "final_retry":
        operation = uuid5(run, "render:0")
    settings.creation_lab_actor_id = actor
    settings.meta_encryption_key = SecretStr(Fernet.generate_key().decode())
    requests = LabMotionRequests(settings, database, run)
    value = {"purpose": "storyboard", "composition": {"concept": "synthetic"}}
    if state == "render_retry":
        from app.tests.unit.test_motion_storyboards import boarded

        comp = boarded().model_copy(update={"html": "<html><head></head><body></body></html>"})
        target = next(e.id for scene in comp.motion_plan.scenes for e in scene.elements if e.role == "text")
        value.update(composition=comp.model_dump(mode="json"), recovery_context={})
    if state == "replaced_insert":
        value["recovery_context"] = {"approved_visual_insert": {"sha256": "a" * 64}}
    if state == "resample":
        from app.services.motion_storyboard_frames import storyboard_moments
        from app.tests.unit.test_motion_staging import staged_composition, staged_context

        comp, ctx = staged_composition(), staged_context()
        original = storyboard_moments(comp, ctx)
        ctx["approved_visual_insert"] = {"start_frame": 3, "end_frame": 20, "return_blend_frames": 4}
        value.update(composition=comp.model_dump(mode="json"), recovery_context=ctx, moments=original)
    if state in {"second_revision", "saved_feedback"}:
        value["visual_round"] = 1
    if state in {"quota", "uncertain"}:
        value = {"payload": {"input": [{"content": [{"text": '{"construction_stage":"plan"}'}]}]}}
    if state == "crop_revision":
        from app.tests.unit.test_motion_construction import plan, staged_context

        original = plan()
        document = {"construction_stage": "plan", "authorized_context": staged_context(), "assets": []}
        document["authorized_context"]["output"]["duration_ms"] = original.motion_plan.duration_ms
        value = {"payload": {"input": [{"content": [{"text": json.dumps(document)}]}]}}
    async with admin.begin() as session:
        await session.execute(text("INSERT INTO platform_staff(actor_id) VALUES(:actor)"), {"actor": actor})
        await session.execute(
            text("INSERT INTO businesses(id,tenant_id,name,timezone) VALUES(:id,:tenant,'Synthetic','UTC')"),
            {"id": business, "tenant": seeded["t1"]},
        )
        await session.execute(
            text("""INSERT INTO creation_lab_runs
            (id,actor_id,tenant_id,business_id,operation_id,request_hash,format,mode,
             instruction_ciphertext,budget_usd_micros,flow_version)
            VALUES(:run,:actor,:tenant,:business,:run,:hash,:format,'automatic',:cipher,3000000,2)"""),
            {
                "run": run,
                "actor": actor,
                "tenant": seeded["t1"],
                "business": business,
                "format": "story_video" if state == "received" else "reel",
                "hash": "a" * 64,
                "cipher": requests.context.seal({"instruction": "Synthetic"}),
            },
        )
        await session.execute(
            text("""INSERT INTO creation_lab_effects(id,run_id,kind,request_hash,state,reserved_usd_micros)
            VALUES(:id,:run,'render',:sha,:state,0)"""),
            {
                "id": operation,
                "run": run,
                "sha": digest(value),
                "state": "received"
                if state
                in {
                    "pending_insert",
                    "second_revision",
                    "approved_insert",
                    "replaced_insert",
                    "resample",
                    "quota",
                    "review_stream",
                    "review_credit",
                    "saved_feedback",
                    "crop_revision",
                }
                else "claimed"
                if state in {"render_retry", "final_retry", "operator_revision"}
                else state,
            },
        )
        await session.execute(
            text("""INSERT INTO creation_lab_trace(id,run_id,effect_id,stage,slot,payload_ciphertext)
            VALUES(:id,:run,:effect,'render','request',:cipher)"""),
            {"id": uuid4(), "run": run, "effect": operation, "cipher": requests.context.seal({"value": value})},
        )
        await session.execute(
            text("""UPDATE creation_lab_runs SET state='uncertain',finished_at=now(),
            trace_expires_at=now()+interval '7 days' WHERE id=:run"""),
            {"run": run},
        )

    async def normalize(session, row):
        return {**row, "max_corrections": 1}

    monkeypatch.setattr(requests, "normalized", normalize)
    monkeypatch.setattr(requests, "current", requests.scope)
    with pytest.raises(AuthError, match="CREATION_LAB_RECOVERY_SOURCE_MISSING"):
        await request_resume(requests, actor, uuid4())
    if state == "saved_feedback":
        from app.schemas.motion_production import MotionReview
        from app.tests.unit.test_motion_ai import review_data

        prior = uuid4()
        review_op = uuid5(prior, "visual-review")
        report = MotionReview.model_validate(review_data(revise=True)).model_dump(mode="json")
        async with admin.begin() as session:
            await session.execute(text("UPDATE creation_lab_runs SET execution_event_id=:prior, "
                "failure_code='MOTION_STORYBOARD_VISUAL_REVISION_REQUIRED' WHERE id=:run"), {"prior": prior, "run": run})
            await session.execute(text("INSERT INTO creation_lab_effects(id,run_id,kind,state,request_hash,reserved_usd_micros) "
                "VALUES(:id,:run,'review','received',:hash,0)"), {"id": review_op, "run": run, "hash": "a"*64})
            for key, linked, stage, slot, payload in (
                (prior, operation, "storyboard_recovery", "evidence", {}),
                (uuid5(prior, "review-feedback"), None, "storyboard_recovery", "evidence",
                 {"source": str(operation), "primary_gap": report["issues"][0]}),
                (uuid4(), review_op, "review", "response", {"review": report}),
            ):
                await session.execute(text("INSERT INTO creation_lab_trace "
                    "(id,run_id,effect_id,stage,slot,payload_ciphertext) VALUES(:id,:run,:effect,:stage,:slot,:data)"),
                    {"id": key, "run": run, "effect": linked, "stage": stage, "slot": slot,
                     "data": requests.context.seal({"value": payload})})
        with pytest.raises(AuthError, match="VISUAL_REVISION_LIMIT"):
            await request_resume(requests, actor, operation, uuid5(operation, "apply-saved-review"))
        attempt = uuid5(operation, "apply-saved-review:round-2")
        first = await request_resume(requests, actor, operation, attempt, authorize_second_visual_round=True)
        assert first["state"] == "queued"
        assert first == await request_resume(requests, actor, operation, attempt, authorize_second_visual_round=True)
        return
    if state in {"review_stream", "review_credit"}:
        from app.services.creation_lab_motion_resume import resume_id

        funded = state == "review_credit"
        prior = resume_id(run, uuid5(operation, "authorized-review-retry")) if funded else operation
        attempt = uuid5(operation, "funded-review-retry" if funded else "authorized-review-retry")
        failure = "MOTION_AI_CREDITS_EXHAUSTED" if funded else "MOTION_AI_STREAM_INCOMPLETE"
        review = uuid5(prior, "visual-review")
        async with admin.begin() as session:
            await session.execute(text(
                "UPDATE creation_lab_runs SET execution_event_id=:prior,failure_code=:failure WHERE id=:run"
            ), {"prior": prior, "failure": failure, "run": run})
            await session.execute(text(
                "INSERT INTO creation_lab_effects(id,run_id,kind,provider,state,request_hash,reserved_usd_micros) "
                "VALUES(:id,:run,'review','openai',:state,:hash,850000)"
            ), {"id": review, "run": run, "state": "received" if funded else "uncertain", "hash": "a"*64})
        if funded:
            with pytest.raises(AuthError, match="SOURCE_MISSING"):
                await request_resume(requests, actor, operation, attempt)
            refusal = {"error_code": failure, "raw_response_base64": base64.b64encode(
                b'{"error":{"code":"credit_balance_exhausted"}}'
            ).decode()}
            async with admin.begin() as session:
                await session.execute(text(
                    "INSERT INTO creation_lab_trace(id,run_id,effect_id,stage,slot,payload_ciphertext) "
                    "VALUES(:id,:run,:review,'review','response',:cipher)"
                ), {"id": uuid4(), "run": run, "review": review, "cipher": requests.context.seal({"value": refusal})})
        first = await request_resume(requests, actor, operation, attempt)
        assert first["state"] == "queued"
        assert first == await request_resume(requests, actor, operation, attempt)
        return
    if state == "final_retry":
        from app.services.creation_lab_motion_resume import retry_approved_render

        with pytest.raises(AuthError, match="INELIGIBLE"):
            await retry_approved_render(requests, actor)
        async with admin.begin() as session:
            args = {
                "run": run,
                "approval": uuid5(run, "motion.storyboard_approved"),
                "board": uuid4(),
                "sha": digest(value),
            }
            await session.execute(
                text("""UPDATE creation_lab_runs SET state='failed',
                failure_code='MOTION_VIDEO_READABLE_ACTION_OVERLAY_REQUIRED',
                execution_event_id=:approval WHERE id=:run"""),
                args,
            )
            await session.execute(
                text("""INSERT INTO creation_lab_trace(id,run_id,stage,slot,payload_ciphertext)
                VALUES(:board,:run,'storyboard','evidence','synthetic')"""),
                args,
            )
            await session.execute(
                text("""INSERT INTO creation_lab_checkpoints
                (run_id,stage,trace_id,content_sha256,decision,decision_hash,decision_trace_id,consumed)
                VALUES(:run,'storyboard',:board,:sha,'approve',:sha,:board,true)"""),
                args,
            )
        first = await retry_approved_render(requests, actor)
        assert await retry_approved_render(requests, actor) == first
        return
    if state == "crop_revision":
        async with admin.begin() as session:
            await session.execute(
                text("UPDATE creation_lab_runs SET failure_code='MOTION_VIDEO_CROP_UNSAFE' WHERE id=:run"),
                {"run": run},
            )
            await session.execute(
                text("UPDATE creation_lab_effects SET kind='generate',provider='openai' WHERE id=:op"),
                {"op": operation},
            )
            await session.execute(
                text(
                    "INSERT INTO creation_lab_trace(id,run_id,effect_id,stage,slot,payload_ciphertext) "
                    "VALUES(:id,:run,:op,'generate','response',:cipher)"
                ),
                {
                    "id": uuid4(),
                    "run": run,
                    "op": operation,
                    "cipher": requests.context.seal({"value": {"construction_plan": original.model_dump(mode="json")}}),
                },
            )
        revised = original.model_copy(update={"concept": "Apresentar as ofertas do briefing"})
        attempt = uuid4()
        first = await request_resume(requests, actor, operation, attempt, revised)
        assert first["state"] == "queued"
        assert first == await request_resume(requests, actor, operation, attempt, revised)
        return
    if state in {"quota", "uncertain"}:
        retry = uuid5(operation, "authorized-plan-retry")
        async with admin.begin() as session:
            await session.execute(
                text("UPDATE creation_lab_runs SET failure_code=:code WHERE id=:run"),
                {"run": run, "code": "MOTION_AI_HTTP_FAILED" if state == "quota" else "MOTION_AI_STREAM_INCOMPLETE"},
            )
            await session.execute(
                text("UPDATE creation_lab_effects SET kind='generate',provider='openai' WHERE id=:op"),
                {"op": operation},
            )
        if state == "quota":
            with pytest.raises(AuthError, match="SOURCE_MISSING"):
                await request_resume(requests, actor, operation, retry, retry_interrupted_plan=True)
            receipt = {
                "error_code": "MOTION_AI_HTTP_FAILED",
                "raw_response_base64": base64.b64encode(b'{"error":{"code":"credit_balance_exhausted"}}').decode(),
            }
            async with admin.begin() as session:
                await session.execute(
                    text(
                        "INSERT INTO creation_lab_trace(id,run_id,effect_id,stage,slot,payload_ciphertext) "
                        "VALUES(:id,:run,:effect,'generate','response',:cipher)"
                    ),
                    {
                        "id": uuid4(),
                        "run": run,
                        "effect": operation,
                        "cipher": requests.context.seal({"value": receipt}),
                    },
                )
        with pytest.raises(AuthError, match="INELIGIBLE"):
            await request_resume(requests, actor, operation, uuid4(), retry_interrupted_plan=True)
        first = await request_resume(requests, actor, operation, retry, retry_interrupted_plan=True)
        assert first == await request_resume(requests, actor, operation, retry, retry_interrupted_plan=True)
        return
    if state == "second_revision":
        direction = "Give the product a separate beat"
        attempt = uuid4()
        with pytest.raises(AuthError, match="INELIGIBLE"):
            await request_resume(requests, actor, operation, attempt, additional_visual_direction=direction)
        async with admin.begin() as session:
            await session.execute(
                text(
                    "UPDATE creation_lab_runs SET state='failed', "
                    "failure_code='MOTION_STORYBOARD_VISUAL_REVISION_LIMIT',execution_event_id=:effect WHERE id=:run"
                ),
                {"effect": operation, "run": run},
            )
        first = await request_resume(requests, actor, operation, attempt, additional_visual_direction=direction)
        assert first["state"] == "queued"
        assert first == await request_resume(requests, actor, operation, attempt, additional_visual_direction=direction)
        with pytest.raises(AuthError, match="CONFLICT"):
            await request_resume(requests, actor, operation, attempt, additional_visual_direction="Different edit")
        return
    if state == "resample":
        attempt = uuid5(operation, "resample-approved-insert")
        with pytest.raises(AuthError, match="INELIGIBLE"):
            await request_resume(requests, actor, operation, attempt)
        async with admin.begin() as session:
            await session.execute(
                text("UPDATE creation_lab_runs SET failure_code='MOTION_STORYBOARD_REVIEW_INSUFFICIENT' WHERE id=:run"),
                {"run": run},
            )
        measurement = {"first_frame": 8, "frame_hashes": ["1" * 64] * 6}
        first = await request_resume(requests, actor, operation, attempt, reading_evidence=measurement)
        assert first["state"] == "queued"
        assert first == await request_resume(requests, actor, operation, attempt, reading_evidence=measurement)
        with pytest.raises(AuthError, match="CONFLICT"):
            await request_resume(requests, actor, operation, attempt)
        return
    if state in {"approved_insert", "replaced_insert", "pending_insert"}:
        insert = (b"0000ftyp0000", 8, 20, 2, "Synthetic transition")
        attempt = uuid4()
        with pytest.raises(AuthError, match="INELIGIBLE"):
            await request_resume(requests, actor, operation, attempt, approved_insert=insert)
        async with admin.begin() as session:
            await session.execute(
                text("UPDATE creation_lab_runs SET failure_code='MOTION_STAGING_REQUIRES_PLAN_REVISION' WHERE id=:run"),
                {"run": run},
            )
        if state == "pending_insert":
            async with database.transaction(seeded["t1"], actor) as session:
                for column in ("trace_id", "content_sha256"):
                    assert await session.scalar(
                        text("""SELECT has_column_privilege(current_user,
                        'creation_lab_checkpoints', :column, 'UPDATE')"""),
                        {"column": column},
                    )
            board = uuid5(operation, "board")
            args = {"run": run, "op": operation, "board": board, "sha": digest(value)}
            async with admin.begin() as session:
                await session.execute(
                    text("""UPDATE creation_lab_runs SET state='awaiting_approval',
                    failure_code=NULL, execution_event_id=:op WHERE id=:run"""),
                    args,
                )
                await session.execute(
                    text("""INSERT INTO creation_lab_trace(id,run_id,stage,slot,payload_ciphertext)
                    VALUES(:board,:run,'storyboard','evidence','synthetic')"""),
                    args,
                )
                await session.execute(
                    text("""INSERT INTO creation_lab_checkpoints(run_id,stage,trace_id,content_sha256)
                    VALUES(:run,'storyboard',:board,:sha)"""),
                    args,
                )
            with pytest.raises(AuthError, match="INELIGIBLE"):
                await request_resume(requests, actor, uuid4(), uuid4(), approved_insert=insert)
        if state == "replaced_insert":
            async with admin.begin() as session:
                await session.execute(
                    text(
                        "UPDATE creation_lab_runs SET failure_code='MOTION_STORYBOARD_REVIEW_INSUFFICIENT', "
                        "execution_event_id=:op WHERE id=:run"
                    ),
                    {"run": run, "op": operation},
                )
        first = await request_resume(requests, actor, operation, attempt, approved_insert=insert)
        assert first == await request_resume(requests, actor, operation, attempt, approved_insert=insert)
        with pytest.raises(AuthError, match="CONFLICT"):
            await request_resume(requests, actor, operation, attempt, approved_insert=(*insert[:4], "Other edit"))
        if state == "pending_insert":
            async with admin.begin() as session:
                await session.execute(
                    text("""UPDATE creation_lab_runs SET state='failed',
                    failure_code='MOTION_AI_RESPONSE_INVALID' WHERE id=:run"""),
                    {"run": run},
                )
            with pytest.raises(AuthError, match="INELIGIBLE"):
                await request_resume(requests, actor, operation, uuid4(), approved_insert=insert)
            changed = (b"1111ftyp1111", *insert[1:])
            again = await request_resume(requests, actor, operation, uuid4(), approved_insert=changed)
            assert again["state"] == "queued"
        return
    if state == "operator_revision":
        async with admin.begin() as session:
            await session.execute(
                text("UPDATE creation_lab_runs SET state='failed', failure_code='MOTION_RENDER_EXECUTION_FAILED', "
                     "execution_event_id=:op WHERE id=:run"),
                {"run": run, "op": operation},
            )
        note = "Na segunda cena, a forma cobre o texto."
        key = uuid5(operation, "operator-storyboard-revision:" + digest(note))
        result = await request_resume(requests, actor, operation, key, additional_visual_direction=note)
        assert result["state"] == "queued"
        assert result == await request_resume(requests, actor, operation, key, additional_visual_direction=note)
        return
    if state == "render_retry":
        async with admin.begin() as session:
            await session.execute(
                text(
                    "UPDATE creation_lab_runs SET state='failed', failure_code='MOTION_RENDER_EXECUTION_FAILED', "
                    "execution_event_id=:effect WHERE id=:run"
                ),
                {"run": run, "effect": operation},
            )
        with pytest.raises(AuthError, match="SOURCE_MISSING"):
            await request_resume(requests, actor)
        attempt = uuid4()
        styles = {target: {"weight": 700}}
        with pytest.raises(AuthError, match="INELIGIBLE"):
            await request_resume(requests, actor, uuid4(), attempt, text_adjustments=styles)
        first = await request_resume(requests, actor, operation, attempt, text_adjustments=styles)
        assert first["state"] == "queued"
        assert first == await request_resume(requests, actor, operation, attempt, text_adjustments=styles)
        with pytest.raises(AuthError, match="CONFLICT"):
            await request_resume(requests, actor, operation, attempt, text_adjustments={target: {"weight": 400}})
        return
    if state == "claimed":
        with pytest.raises(AuthError, match="CREATION_LAB_RECOVERY_SOURCE_MISSING"):
            await request_resume(requests, actor, operation)
        async with admin.begin() as session:
            await session.execute(
                text(
                    "UPDATE creation_lab_runs SET state='failed', "
                    "failure_code='MOTION_VIDEO_KIT_OVERLAY_REQUIRED' WHERE id=:run"
                ),
                {"run": run},
            )
    if state == "received":
        async with admin.begin() as session:
            await session.execute(
                text("UPDATE creation_lab_runs SET failure_code='MOTION_STAGING_REQUIRES_PLAN_REVISION' WHERE id=:run"),
                {"run": run},
            )
        with pytest.raises(AuthError, match="MOTION_STAGING_REQUIRES_PLAN_REVISION"):
            await request_resume(requests, actor, operation)
        async with admin.begin() as session:
            await session.execute(text("UPDATE creation_lab_runs SET failure_code=NULL WHERE id=:run"), {"run": run})
    from app.tests.unit.test_motion_staging import staged_plan

    with pytest.raises(AuthError, match="CREATION_LAB_RECOVERY_INELIGIBLE"):
        await request_resume(requests, actor, operation, uuid4(), staged_plan())
    attempt = uuid4()
    first = await request_resume(requests, actor, operation, attempt)
    assert first["source_effect_id"] == operation
    assert first == await request_resume(requests, actor, operation, attempt)
    with pytest.raises(AuthError, match="CREATION_LAB_RECOVERY_CONFLICT"):
        await request_resume(requests, actor, operation, attempt, staged_plan())
    with pytest.raises(AuthError, match="CREATION_LAB_RECOVERY_CONFLICT"):
        await request_resume(requests, actor, uuid4(), attempt)
    with pytest.raises(AuthError, match="CREATION_LAB_RECOVERY_INELIGIBLE"):
        await request_resume(requests, actor, operation, uuid4())
    async with admin.begin() as session:
        assert (
            await session.scalar(text("SELECT count(*) FROM outbox_events WHERE id=:id"), {"id": first["event_id"]})
            == 1
        )
