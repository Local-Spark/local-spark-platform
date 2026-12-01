"""Release a Lab motion hold once the provider has returned verifiable metered usage."""

import base64
import binascii
import json
from typing import TYPE_CHECKING, Any
from uuid import UUID, uuid5

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.services.motion_context import digest

if TYPE_CHECKING:
    from app.services.creation_lab_execution import CreationLabExecution


def verified_usage(request: dict[str, Any], response: dict[str, Any], estimate: int) -> bool:
    usage = response.get("usage")
    if not response.get("provider_request_id") or not isinstance(usage, dict):
        return False
    counts: list[Any] = [usage.get("input_tokens"), usage.get("output_tokens")]
    rates: list[Any] = [request.get("input_rate"), request.get("output_rate")]
    if any(type(v) is not int or v < 0 for v in counts) or any(type(v) is not int or v <= 0 for v in rates):
        return False
    if (
        not sum(counts)
        or (sum(n * rate for n, rate in zip(counts, rates, strict=True)) + 999999) // 1000000 != estimate
    ):
        return False
    try:
        encoded = response.get("raw_response") or response["raw_response_base64"]
        receipt = json.loads(base64.b64decode(encoded, validate=True))
        return (
            isinstance(receipt, dict)
            and receipt.get("status") in {"completed", "incomplete"}
            and isinstance(receipt.get("usage"), dict)
            and all(
                type(receipt["usage"].get(k)) is int and receipt["usage"][k] == usage[k]
                for k in ("input_tokens", "output_tokens")
            )
        )
    except (KeyError, ValueError, TypeError, binascii.Error):
        return False


async def settle_motion_hold(
    execution: "CreationLabExecution", session: AsyncSession, run: UUID, operation: UUID
) -> int:
    """Caller owns the run's exclusive guard. The durable event fences repeated reconciliation."""
    event = uuid5(operation, "lab-metered-cost")
    params = {"run": run, "operation": operation, "event": event}
    record = (
        (
            await session.execute(
                text("""
        SELECT e.request_hash,e.reserved_usd_micros,e.estimated_usd_micros,
               q.payload_ciphertext AS request,r.payload_ciphertext AS response,r.id AS trace
        FROM creation_lab_effects e JOIN creation_lab_runs l ON l.id=e.run_id
        JOIN creation_lab_trace q ON q.run_id=e.run_id AND q.effect_id=e.id AND q.slot='request'
        JOIN creation_lab_trace r ON r.run_id=e.run_id AND r.effect_id=e.id AND r.slot='response'
        WHERE e.id=:operation AND e.run_id=:run AND l.origin='lab' AND e.provider='openai'
          AND e.kind IN ('generate','correct','review') AND e.commercial_reservation_id IS NULL
          AND e.state='received' AND e.estimated_usd_micros BETWEEN 1 AND e.reserved_usd_micros-1
          AND NOT EXISTS (SELECT 1 FROM creation_lab_events WHERE run_id=:run AND event_id=:event)
        """),
                params,
            )
        )
        .mappings()
        .one_or_none()
    )
    if not record:
        return 0
    request = execution.cipher.open(record["request"])["value"]
    response = execution.cipher.open(record["response"])["value"]
    if digest(request) != record["request_hash"] or not verified_usage(
        request, response, record["estimated_usd_micros"]
    ):
        return 0
    release = int(record["reserved_usd_micros"] - record["estimated_usd_micros"])
    await session.execute(
        text("UPDATE creation_lab_runs SET committed_usd_micros=committed_usd_micros-:release WHERE id=:run"),
        {"run": run, "release": release},
    )
    await execution.event(session, run, event, "effect.cost_settled", record["trace"])
    return release
