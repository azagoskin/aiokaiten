from __future__ import annotations

from ..models.card_child import CardChild
from .base import BaseResource


class CardChildrenResource(BaseResource):
    async def add(self, card_id: int, child_card_id: int) -> CardChild:
        payload = await self._post(
            f"/cards/{card_id}/children", json={"card_id": child_card_id}
        )
        return self._load(CardChild, payload)

    async def list(self, card_id: int) -> list[CardChild]:
        data = await self._get(f"/cards/{card_id}/children")
        return self._load_list(CardChild, data)

    async def remove(self, card_id: int, child_card_id: int) -> None:
        await self._delete(f"/cards/{card_id}/children/{child_card_id}")
