from __future__ import annotations

from ..models.card_checklist import (
    CardChecklistItem,
    CardChecklistItemCreate,
    CardChecklistItemUpdate,
)
from .base import BaseResource


class CardChecklistItemsResource(BaseResource):
    async def add(
        self, card_id: int, checklist_id: int, data: CardChecklistItemCreate
    ) -> CardChecklistItem:
        payload = await self._post(
            f"/cards/{card_id}/checklists/{checklist_id}/items",
            json=data.model_dump(exclude_none=True),
        )
        return CardChecklistItem.model_validate(payload)

    async def update(
        self,
        card_id: int,
        checklist_id: int,
        item_id: int,
        data: CardChecklistItemUpdate,
    ) -> CardChecklistItem:
        payload = await self._patch(
            f"/cards/{card_id}/checklists/{checklist_id}/items/{item_id}",
            json=data.model_dump(exclude_none=True),
        )
        return CardChecklistItem.model_validate(payload)

    async def remove(self, card_id: int, checklist_id: int, item_id: int) -> None:
        await self._delete(f"/cards/{card_id}/checklists/{checklist_id}/items/{item_id}")
