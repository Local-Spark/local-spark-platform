from uuid import UUID, uuid4

import pytest
from cryptography.fernet import Fernet
from pydantic import SecretStr
from sqlalchemy import text

from app.services.creation_lab_cost_settlement import settle_motion_hold
from app.services.creation_lab_execution import CreationLabExecution
from app.tests.unit.test_creation_lab_cost_settlement import RATES, receipt

pytestmark = pytest.mark.integration


async def test_received_and_reconciled_metered_effect_releases_hold_only_once(admin, database, seeded, settings):
    actor, business, run, token, operation = (seeded["a1"], uuid4(), uuid4(), uuid4(), uuid4())
    settings.creation_lab_execution_enabled = True
    settings.creation_lab_actor_id = actor
    settings.meta_encryption_key = SecretStr(Fernet.generate_key().decode())
    execution = CreationLabExecution(settings, database)
    async with admin.begin() as session:
        await session.execute(text("INSERT INTO platform_staff(actor_id) VALUES(:actor)"), {"actor": actor})
        await session.execute(
            text("INSERT INTO businesses(id,tenant_id,name,timezone) VALUES(:id,:tenant,'Synthetic','UTC')"),
            {"id": business, "tenant": seeded["t1"]},
        )
        await session.execute(
            text("""INSERT INTO creation_lab_runs
            (id,actor_id,tenant_id,business_id,operation_id,request_hash,format,mode,
             instruction_ciphertext,budget_usd_micros,flow_version,state,execution_token)
            VALUES(:run,:actor,:tenant,:business,:run,:hash,'reel','automatic',:cipher,3000000,2,'running',:token)"""),
            {
                "run": run,
                "actor": actor,
                "tenant": seeded["t1"],
                "business": business,
                "hash": "a" * 64,
                "cipher": execution.cipher.seal({"fixture": True}),
                "token": token,
            },
        )
    await execution.claim(
        actor, run, token, operation, "generate", RATES, reserve=100, provider="openai", model="synthetic"
    )
    await execution.submitted(actor, run, token, operation)
    await execution.received(actor, run, token, operation, receipt(), 18)
    async with database.transaction(UUID(int=0), actor) as session:
        row = await execution.guard(session, actor, run, "admin.creation_lab.budget.read")
        assert row["committed_usd_micros"] == 18
        assert await settle_motion_hold(execution, session, run, operation) == 0
        assert (
            await session.scalar(
                text("SELECT reserved_usd_micros FROM creation_lab_effects WHERE id=:op"), {"op": operation}
            )
            == 100
        )
