"""Bounded Pexels image download; credentials never appear in payloads or errors."""

import hashlib
from typing import Any
from urllib.parse import urlsplit

import httpx
from pydantic import SecretStr

from app.adapters.material_media import FetchedMedia, inspect_media
from app.services.auth import AuthError


class PexelsStock:
    def __init__(self, key: SecretStr, *, transport: httpx.AsyncBaseTransport | None = None):
        self.key, self.transport = key, transport

    async def fetch(self, query: str) -> tuple[FetchedMedia, dict[str, Any]] | None:
        try:
            async with httpx.AsyncClient(transport=self.transport, timeout=20, follow_redirects=False) as client:
                raw = await self._read(
                    client,
                    "https://api.pexels.com/v1/search",
                    256 * 1024,
                    headers={"Authorization": self.key.get_secret_value()},
                    params={"query": query, "per_page": 3, "orientation": "portrait"},
                )
                import json

                photos = json.loads(raw)["photos"]
                if not photos:
                    return None
                photo = min(photos, key=lambda item: int(item["id"]))
                identifier = int(photo["id"])
                url = photo["src"]["large"]
                parsed = urlsplit(url)
                if parsed.scheme != "https" or parsed.netloc != "images.pexels.com" or parsed.username:
                    raise ValueError
                # Authorization is intentionally absent from the image request.
                data = await self._read(client, url, 5 * 1024 * 1024)
                media = FetchedMedia(data, "image/jpeg", hashlib.sha256(data).hexdigest())
                await inspect_media(media, "image")
                return media, dict(
                    provider="pexels",
                    provider_id=str(identifier),
                    license="https://www.pexels.com/license/",
                    query=query,
                    sha256=media.sha256,
                    credit="Photo by " + photo["photographer"] + " on Pexels",
                    source_url=photo["url"],
                )
        except Exception:
            # Network/library exceptions can include credential-bearing requests.
            raise AuthError("MOTION_STOCK_FETCH_FAILED", 409) from None

    @staticmethod
    async def _read(client: httpx.AsyncClient, url: str, limit: int, **kwargs: Any) -> bytes:
        async with client.stream("GET", url, **kwargs) as response:
            response.raise_for_status()
            result = bytearray()
            async for chunk in response.aiter_bytes():
                result.extend(chunk)
                if len(result) > limit:
                    raise ValueError
            return bytes(result)
