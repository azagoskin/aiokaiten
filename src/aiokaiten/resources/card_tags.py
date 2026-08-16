from __future__ import annotations

from ..models.card_tag import CardTag, CardTagCreate
from .base import BaseResource


class CardTagsResource(BaseResource):
    async def add(self, card_id: int, data: CardTagCreate) -> CardTag:
        payload = await self._post(
            f"/cards/{card_id}/tags", json=data.model_dump(exclude_none=True)
        )
        return CardTag.model_validate(payload)

    async def list(self, card_id: int) -> list[CardTag]:
        data = await self._get(f"/cards/{card_id}/tags")
        return [CardTag.model_validate(item) for item in data]

    async def remove(self, card_id: int, tag_id: int) -> None:
        await self._delete(f"/cards/{card_id}/tags/{tag_id}")
