"""Recover a private playable candidate from matching terminal render and upload receipts."""

import hashlib
from uuid import UUID, uuid5

from sqlalchemy import text

from app.services.auth import AuthError
from app.services.creation_lab_drafts import ZERO


async def recover_uploaded_version(execution, store, actor: UUID, run: UUID) -> UUID | None:
    async with execution.database.transaction(ZERO, actor) as session:
        row = await execution.guard(session, actor, run, "admin.creation_lab.artifact.create", read_only=True)
        if row["origin"] != "lab" or row["state"] not in {"failed", "uncertain"}:
            return None
        event = row["execution_event_id"]
        uploads = (
            await session.execute(
                text("""
            SELECT e.id,t.payload_ciphertext FROM creation_lab_effects e
            JOIN creation_lab_trace t ON t.run_id=e.run_id AND t.effect_id=e.id AND t.slot='response'
            WHERE e.run_id=:run AND e.kind='upload' AND e.state='received' AND t.payload_ciphertext IS NOT NULL
            ORDER BY e.created_at DESC
        """),
                {"run": run},
            )
        ).all()
        for operation, cipher in uploads:
            receipt = execution.cipher.open(cipher)["value"]
            key = receipt.get("object_key", "")
            sha = receipt.get("sha256")
            parts = key.rsplit("/", 2)
            if len(parts) != 3 or not parts[1].isascii() or not parts[1].isdecimal():
                continue
            number = int(parts[1])
            if key != f"motion/{row['tenant_id']}/{row['business_id']}/{run}/{number}/{sha}.mp4":
                continue
            namespace = next((ns for ns in (run, event) if ns and uuid5(ns, f"upload:{number}") == operation), None)
            if namespace is None:
                continue
            render = uuid5(namespace, f"render:{number}")
            artifact = uuid5(render, "artifact")
            proof = await session.scalar(
                text("""
                SELECT t.payload_ciphertext FROM creation_lab_effects e
                JOIN creation_lab_trace t ON t.run_id=e.run_id AND t.effect_id=e.id AND t.slot='response'
                WHERE e.id=:render AND e.run_id=:run AND e.kind='render' AND e.state='received'
            """),
                {"render": render, "run": run},
            )
            if proof and execution.cipher.open(proof)["value"]["sha256"] == sha:
                break
        else:
            return None
    data = await store.get_video(key)
    if hashlib.sha256(data).hexdigest() != sha:
        raise AuthError("MOTION_STORAGE_BYTES_CHANGED", 409)
    async with execution.database.transaction(ZERO, actor) as session:
        current = await execution.guard(session, actor, run, "admin.creation_lab.artifact.create")
        if current["execution_event_id"] != event or current["state"] not in {"failed", "uncertain"}:
            return None
        created = await session.scalar(
            text("""
            INSERT INTO creation_lab_versions(id,run_id,number,object_key,sha256,mime_type,size_bytes)
            VALUES(:id,:run,:number,:key,:sha,'video/mp4',:size) ON CONFLICT (id) DO NOTHING RETURNING id
        """),
            {"id": artifact, "run": run, "number": number, "key": key, "sha": sha, "size": len(data)},
        )
        if created:
            await execution.event(
                session, run, uuid5(artifact, "recovered-upload"), "artifact.recorded", uuid5(operation, "response")
            )
    return artifact
