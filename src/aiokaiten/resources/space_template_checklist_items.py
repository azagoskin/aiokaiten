from __future__ import annotations

from ..models.space_template_checklist import (
    SpaceTemplateChecklistItem,
    SpaceTemplateChecklistItemCreate,
    SpaceTemplateChecklistItemUpdate,
)
from .base import BaseResource


class SpaceTemplateChecklistItemsResource(BaseResource):
    async def create(
        self,
        space_uid: str,
        template_checklist_uid: str,
        data: SpaceTemplateChecklistItemCreate,
    ) -> SpaceTemplateChecklistItem:
        payload = await self._post(
            f"/spaces/{space_uid}/template-checklists/{template_checklist_uid}/items",
            json=data.model_dump(exclude_none=True),
        )
        return SpaceTemplateChecklistItem.model_validate(payload)

    async def update(
        self,
        space_uid: str,
        template_checklist_uid: str,
        item_uid: str,
        data: SpaceTemplateChecklistItemUpdate,
    ) -> SpaceTemplateChecklistItem:
        payload = await self._patch(
            f"/spaces/{space_uid}/template-checklists/{template_checklist_uid}/items/{item_uid}",
            json=data.model_dump(exclude_none=True),
        )
        return SpaceTemplateChecklistItem.model_validate(payload)

    async def delete(self, space_uid: str, template_checklist_uid: str, item_uid: str) -> None:
        await self._delete(
            f"/spaces/{space_uid}/template-checklists/{template_checklist_uid}/items/{item_uid}"
        )
