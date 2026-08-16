from __future__ import annotations

from ..models.card_checklist import CardChecklist, CardChecklistCreate, CardChecklistUpdate
from .base import BaseResource


class CardChecklistsResource(BaseResource):
    async def get(self, card_id: int, checklist_id: int) -> CardChecklist:
        data = await self._get(f"/cards/{card_id}/checklists/{checklist_id}")
        return CardChecklist.model_validate(data)

    async def add(self, card_id: int, data: CardChecklistCreate) -> CardChecklist:
        payload = await self._post(
            f"/cards/{card_id}/checklists", json=data.model_dump(exclude_none=True)
        )
        return CardChecklist.model_validate(payload)

    async def update(
        self, card_id: int, checklist_id: int, data: CardChecklistUpdate
    ) -> CardChecklist:
        payload = await self._patch(
            f"/cards/{card_id}/checklists/{checklist_id}", json=data.model_dump(exclude_none=True)
        )
        return CardChecklist.model_validate(payload)

    async def remove(self, card_id: int, checklist_id: int) -> None:
        await self._delete(f"/cards/{card_id}/checklists/{checklist_id}")
