from __future__ import annotations

from ..models.space_template_checklist import (
    SpaceTemplateChecklist,
    SpaceTemplateChecklistCreate,
    SpaceTemplateChecklistUpdate,
)
from .base import BaseResource


class SpaceTemplateChecklistsResource(BaseResource):
    async def create(
        self, space_uid: str, data: SpaceTemplateChecklistCreate
    ) -> SpaceTemplateChecklist:
        payload = await self._post(
            f"/spaces/{space_uid}/template-checklists", json=data.model_dump(exclude_none=True)
        )
        return SpaceTemplateChecklist.model_validate(payload)

    async def list(self, space_uid: str) -> list[SpaceTemplateChecklist]:
        data = await self._get(f"/spaces/{space_uid}/template-checklists")
        return [SpaceTemplateChecklist.model_validate(item) for item in data]

    async def update(
        self,
        space_uid: str,
        template_checklist_uid: str,
        data: SpaceTemplateChecklistUpdate,
    ) -> SpaceTemplateChecklist:
        payload = await self._patch(
            f"/spaces/{space_uid}/template-checklists/{template_checklist_uid}",
            json=data.model_dump(exclude_none=True),
        )
        return SpaceTemplateChecklist.model_validate(payload)

    async def delete(self, space_uid: str, template_checklist_uid: str) -> None:
        await self._delete(f"/spaces/{space_uid}/template-checklists/{template_checklist_uid}")
