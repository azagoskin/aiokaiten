from __future__ import annotations

from ..models.checklist import ChecklistItem, ChecklistItemCreate, ChecklistItemUpdate
from .base import BaseResource


class ChecklistItemsResource(BaseResource):
    async def add(self, checklist_id: int, data: ChecklistItemCreate) -> ChecklistItem:
        payload = await self._post(
            f"/checklists/{checklist_id}/items", json=data.model_dump(exclude_none=True)
        )
        return ChecklistItem.model_validate(payload)

    async def update(
        self, checklist_id: int, item_id: int, data: ChecklistItemUpdate
    ) -> ChecklistItem:
        payload = await self._patch(
            f"/checklists/{checklist_id}/items/{item_id}",
            json=data.model_dump(exclude_none=True),
        )
        return ChecklistItem.model_validate(payload)

    async def delete(self, checklist_id: int, item_id: int) -> None:
        await self._delete(f"/checklists/{checklist_id}/items/{item_id}")
