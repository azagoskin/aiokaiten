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
            f"/spaces/{space_uid}/template-checklists", json=self._dump(data)
        )
        return self._load(SpaceTemplateChecklist, payload)

    async def list(self, space_uid: str) -> list[SpaceTemplateChecklist]:
        data = await self._get(f"/spaces/{space_uid}/template-checklists")
        return self._load_list(SpaceTemplateChecklist, data)

    async def update(
        self,
        space_uid: str,
        template_checklist_uid: str,
        data: SpaceTemplateChecklistUpdate,
    ) -> SpaceTemplateChecklist:
        payload = await self._patch(
            f"/spaces/{space_uid}/template-checklists/{template_checklist_uid}",
            json=self._dump(data),
        )
        return self._load(SpaceTemplateChecklist, payload)

    async def delete(self, space_uid: str, template_checklist_uid: str) -> None:
        await self._delete(
            f"/spaces/{space_uid}/template-checklists/{template_checklist_uid}"
        )
