"""Encrypted creative trace shares the lab transaction and restricted visibility."""

from uuid import UUID, uuid4, uuid5

import pytest
from cryptography.fernet import Fernet
from pydantic import SecretStr
from sqlalchemy import text

from app.services.creation_lab_motion_context import LabMotionContext
from app.services.motion_gallery import capture_brief, persist_brief, validate_brief
from app.tests.unit.test_motion_gallery import context

pytestmark = pytest.mark.integration


async def test_gallery_trace_roundtrip_and_rollback(admin, database, seeded, settings):
    settings.meta_encryption_key = SecretStr(Fernet.generate_key().decode())
    actor, tenant = seeded["a1"], seeded["t1"]
    run, business = uuid4(), uuid4()
    cipher = LabMotionContext(settings, run)
    snapshot = context()
    snapshot.update(capture_brief(snapshot, str(run), "2026-11-25T12:00:00+00:00"))
    async with admin.begin() as session:
        await session.execute(text("INSERT INTO platform_staff(actor_id) VALUES(:actor)"), {"actor": actor})
        await session.execute(
            text(
                "INSERT INTO businesses(id,tenant_id,name,timezone) "
                "VALUES(:id,:tenant,'Synthetic gallery','America/Sao_Paulo')"
            ),
            {"id": business, "tenant": tenant},
        )
        await session.execute(
            text("""INSERT INTO creation_lab_runs
          (id,actor_id,tenant_id,business_id,operation_id,request_hash,format,mode,
           instruction_ciphertext,budget_usd_micros,flow_version)
          VALUES(:run,:actor,:tenant,:business,:run,:hash,'reel','automatic',:cipher,3000000,2)"""),
            {
                "run": run,
                "actor": actor,
                "tenant": tenant,
                "business": business,
                "hash": "a" * 64,
                "cipher": cipher.seal({"instruction": "Synthetic"}),
            },
        )

    async def save(session):
        await session.execute(text("SELECT set_config('app.creation_lab_run_id',:run,true)"), {"run": str(run)})
        await persist_brief(session, run, snapshot, cipher.seal)

    with pytest.raises(RuntimeError, match="rollback"):
        async with database.transaction(tenant, actor) as session:
            await save(session)
            raise RuntimeError("rollback")
    async with admin.begin() as session:
        assert (
            await session.scalar(text("SELECT count(*) FROM creation_lab_trace WHERE run_id=:run"), {"run": run}) == 0
        )
    async with database.transaction(tenant, actor) as session:
        await save(session)
        payload = await session.scalar(
            text("SELECT payload_ciphertext FROM creation_lab_trace WHERE id=:id"), {"id": uuid5(run, "creative_brief")}
        )
        assert "warm-ambient" not in payload
        restored = cipher.open(payload)
        assert restored["value"] == snapshot["creative_brief"]
        assert restored["sha256"] == snapshot["creative_brief_sha256"]
        assert validate_brief({**snapshot, "creative_brief": restored["value"]}) == restored["value"]
    async with database.transaction(UUID(int=0), seeded["a2"]) as session:
        assert (
            await session.scalar(text("SELECT count(*) FROM creation_lab_trace WHERE run_id=:run"), {"run": run}) == 0
        )
