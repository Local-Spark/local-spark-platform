"""Read ordered page assets through the restricted Lab service after trace expiry."""

import hashlib
from unittest.mock import AsyncMock
from uuid import UUID, uuid4

import pytest
from cryptography.fernet import Fernet
from pydantic import SecretStr
from sqlalchemy import text

from app.services.auth import AuthError
from app.services.content_pieces import PieceArtifact
from app.services.creation_lab_carousel import RenderedPage, write_pages
from app.services.creation_lab_results import CreationLabResults

pytestmark = pytest.mark.integration


async def test_page_result_is_ordered_scoped_and_byte_verified(admin, database, seeded, settings):
    actor, tenant = seeded["a1"], seeded["t1"]
    business, run, version = uuid4(), uuid4(), uuid4()
    settings.creation_lab_actor_id = actor
    settings.meta_encryption_key = SecretStr(Fernet.generate_key().decode())
    service = CreationLabResults(settings, database)
    pages = tuple(
        RenderedPage(
            uuid4(),
            PieceArtifact(uuid4(), f"synthetic/{i}", hashlib.sha256(bytes([i])).hexdigest(), "video/mp4", 1),
            5000 + i,
        )
        for i in range(3)
    )
    async with admin.begin() as session:
        await session.execute(text("INSERT INTO platform_staff(actor_id) VALUES(:a)"), {"a": actor})
        await session.execute(
            text("INSERT INTO businesses(id,tenant_id,name,timezone) VALUES(:b,:t,'Synthetic','UTC')"),
            {"b": business, "t": tenant},
        )
        await session.execute(
            text("""INSERT INTO creation_lab_runs
                (id,actor_id,tenant_id,business_id,operation_id,request_hash,format,mode,
                instruction_ciphertext,budget_usd_micros,flow_version)
                VALUES(:r,:a,:t,:b,:r,:h,'auto','automatic',:cipher,3000000,2)"""),
            {
                "r": run,
                "a": actor,
                "t": tenant,
                "b": business,
                "h": "a" * 64,
                "cipher": service.execution.cipher.seal({"fixture": True}),
            },
        )
        await session.execute(
            text("""INSERT INTO creation_lab_effects(id,run_id,kind,request_hash,state,reserved_usd_micros)
                VALUES(:op,:r,'render',:h,'received',0)"""),
            [{"op": p.operation_id, "r": run, "h": "a" * 64} for p in pages],
        )
        await session.execute(
            text("""INSERT INTO creation_lab_versions(id,run_id,number,object_key,sha256,mime_type,size_bytes)
                VALUES(:v,:r,0,'synthetic/cover',:h,'video/mp4',1)"""),
            {"v": version, "r": run, "h": pages[0].artifact.sha256},
        )
    async with database.transaction(UUID(int=0), actor) as session:
        await service.execution.guard(session, actor, run, "admin.creation_lab.artifact.create")
        with pytest.raises(AuthError, match="MOTION_CAROUSEL_PAGE_SET_INVALID"):
            await write_pages(session, version, pages[:2])
        await write_pages(session, version, pages)
    result = await service.list(actor, run)
    assert [p["sha256"] for p in result["versions"][0]["pages"]] == [p.artifact.sha256 for p in pages]
    service.store.get_video = AsyncMock(return_value=b"\x01")
    assert await service.download(actor, run, version, 2) == ("video/mp4", b"\x01")
    service.store.get_video.assert_awaited_once_with("synthetic/1")
    with pytest.raises(AuthError, match="CREATION_LAB_RESULT_CHANGED"):
        await service.download(actor, run, version, 3)
    with pytest.raises(AuthError, match="CREATION_LAB_VERSION_NOT_FOUND"):
        await service.download(actor, run, version, 4)
