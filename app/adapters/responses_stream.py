"""Bounded Responses SSE transport; partial text is never a validated result.

Protocol: https://developers.openai.com/api/reference/resources/responses/streaming-events
"""

import json
import time
from collections.abc import Awaitable, Callable

import httpx


class ResponsesStreamError(ValueError):
    """A stable protocol outcome, independent of downstream observer errors."""


async def read_responses_stream(
    response: httpx.Response, observe: Callable[[str], Awaitable[None]], *, maximum: int = 4 * 1024 * 1024
) -> bytes:
    response.raise_for_status()
    if "text/event-stream" not in response.headers.get("content-type", ""):
        raise ResponsesStreamError("MOTION_AI_STREAM_REQUIRED")
    buffer = b""
    total = 0
    pending = ""
    emitted = 0
    flushed = time.monotonic()
    async for chunk in response.aiter_bytes():
        total += len(chunk)
        if total > 8 * maximum:
            raise ResponsesStreamError("MOTION_AI_STREAM_TOO_LARGE")
        buffer += chunk
        buffer = buffer.replace(b"\r\n", b"\n")
        while b"\n\n" in buffer:
            block, buffer = buffer.split(b"\n\n", 1)
            lines = [line[5:].lstrip() for line in block.split(b"\n") if line.startswith(b"data:")]
            if not lines:
                continue
            data = b"\n".join(lines)
            if data == b"[DONE]":
                continue
            try:
                event = json.loads(data)
            except (UnicodeDecodeError, json.JSONDecodeError):
                raise ResponsesStreamError("MOTION_AI_STREAM_INVALID") from None
            if not isinstance(event, dict):
                raise ResponsesStreamError("MOTION_AI_STREAM_INVALID")
            kind = event.get("type")
            if kind == "response.output_text.delta":
                delta = event.get("delta")
                if not isinstance(delta, str) or len(delta.encode()) > 65536:
                    raise ResponsesStreamError("MOTION_AI_STREAM_INVALID")
                emitted += len(delta.encode())
                if emitted > maximum:
                    raise ResponsesStreamError("MOTION_AI_STREAM_TOO_LARGE")
                pending += delta
                if len(pending) >= 2048 or time.monotonic() - flushed >= 1:
                    await observe(pending)
                    pending = ""
                    flushed = time.monotonic()
            if kind in {"response.completed", "response.incomplete", "response.failed"}:
                terminal = event.get("response")
                if not isinstance(terminal, dict):
                    raise ResponsesStreamError("MOTION_AI_STREAM_INVALID")
                raw = json.dumps(terminal, ensure_ascii=False, separators=(",", ":")).encode()
                if len(raw) > maximum:
                    raise ResponsesStreamError("MOTION_AI_STREAM_TOO_LARGE")
                if pending:
                    await observe(pending)
                return raw
            if kind == "error":
                # The Responses API can report a terminal refusal as an SSE event on HTTP 200.
                if event.get("code") == "credit_balance_exhausted":
                    return json.dumps({"error": event}).encode()
                raise ResponsesStreamError("MOTION_AI_STREAM_FAILED")
        if len(buffer) > maximum:
            raise ResponsesStreamError("MOTION_AI_STREAM_TOO_LARGE")
    if pending:
        await observe(pending)
    raise ResponsesStreamError("MOTION_AI_STREAM_INCOMPLETE")
