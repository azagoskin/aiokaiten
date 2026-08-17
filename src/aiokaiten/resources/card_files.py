from __future__ import annotations

from typing import Any

from ..models.card_file import CardFile
from .base import BaseResource


class CardFilesResource(BaseResource):
    async def attach(
        self,
        card_id: int,
        *,
        filename: str,
        content: bytes,
        content_type: str | None = None,
    ) -> CardFile:
        payload = await self._put(
            f"/cards/{card_id}/files",
            files={"file": (filename, content, content_type)},
        )
        return self._load(CardFile, payload)

    async def update(
        self, card_id: int, file_id: int, *, card_cover: bool | None = None
    ) -> CardFile:
        json: dict[str, Any] = {}
        if card_cover is not None:
            json["card_cover"] = card_cover
        payload = await self._patch(
            f"/cards/{card_id}/files/{file_id}", json=json
        )
        return self._load(CardFile, payload)

    async def detach(self, card_id: int, file_id: int) -> None:
        await self._delete(f"/cards/{card_id}/files/{file_id}")
