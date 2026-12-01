"""Restricted lab reads restore received effects without productive motion rows."""

from uuid import uuid4

import pytest
from cryptography.fernet import Fernet
from pydantic import SecretStr
from sqlalchemy import text

from app.services.auth import AuthError
from app.services.creation_lab_motion_effects import LabMotionEffects
from app.services.creation_lab_motion_requests import LabMotionRequests

pytestmark = pytest.mark.integration


async def test_lab_effect_restore_is_run_scoped_and_revocable(admin, database, seeded, settings):
    actor, business, run, operation = seeded["a1"], uuid4(), uuid4(), uuid4()
    settings.creation_lab_actor_id = actor
    settings.meta_encryption_key = SecretStr(Fernet.generate_key().decode())
    requests = LabMotionRequests(settings, database, run)
    effects = LabMotionEffects(requests, run)
    value = {"status": "ready", "data": "synthetic"}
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
            VALUES(:run,:actor,:tenant,:business,:run,:hash,'reel','automatic',:cipher,3000000,2)"""),
            {
                "run": run,
                "actor": actor,
                "tenant": seeded["t1"],
                "business": business,
                "hash": "a" * 64,
                "cipher": requests.context.seal({"instruction": "Synthetic"}),
            },
        )
        await session.execute(
            text("""INSERT INTO creation_lab_effects(id,run_id,kind,request_hash,state,reserved_usd_micros)
            VALUES(:id,:run,'generate',:sha,'received',0)"""),
            {"id": operation, "run": run, "sha": "a" * 64},
        )
        await session.execute(
            text("""INSERT INTO creation_lab_trace(id,run_id,effect_id,stage,slot,payload_ciphertext)
            VALUES(:id,:run,:effect,'generate','response',:cipher)"""),
            {"id": uuid4(), "run": run, "effect": operation, "cipher": requests.context.seal({"value": value})},
        )
    row = {"id": run, "actor_id": actor}
    assert await effects.read_response(row, operation) == ("received", value)
    assert await effects.read_response(row, uuid4()) is None
    with pytest.raises(AuthError, match="CREATION_LAB_RUN_MISMATCH"):
        await effects.read_response({**row, "id": uuid4()}, operation)
    async with admin.begin() as session:
        assert await session.scalar(text("SELECT count(*) FROM motion_effects")) == 0
        await session.execute(text("UPDATE platform_staff SET active=false WHERE actor_id=:actor"), {"actor": actor})
    with pytest.raises(AuthError, match="CREATION_LAB_RUN_NOT_FOUND"):
        await effects.read_response(row, operation)
