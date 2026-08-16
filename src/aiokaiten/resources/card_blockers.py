from __future__ import annotations

from ..models.card_blocker import CardBlocker, CardBlockerCreate, CardBlockerUpdate
from .base import BaseResource


class CardBlockersResource(BaseResource):
    async def block(self, card_id: int, data: CardBlockerCreate) -> CardBlocker:
        payload = await self._post(
            f"/cards/{card_id}/blockers", json=data.model_dump(exclude_none=True)
        )
        return CardBlocker.model_validate(payload)

    async def list(self, card_id: int) -> list[CardBlocker]:
        data = await self._get(f"/cards/{card_id}/blockers")
        return [CardBlocker.model_validate(item) for item in data]

    async def update(
        self, card_id: int, blocker_id: int, data: CardBlockerUpdate
    ) -> CardBlocker:
        payload = await self._patch(
            f"/cards/{card_id}/blockers/{blocker_id}", json=data.model_dump(exclude_none=True)
        )
        return CardBlocker.model_validate(payload)

    async def delete(self, card_id: int, blocker_id: int) -> CardBlocker:
        payload = await self._delete(f"/cards/{card_id}/blockers/{blocker_id}")
        return CardBlocker.model_validate(payload)
