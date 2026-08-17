from __future__ import annotations

from ..models.automation import Automation, AutomationCreate, AutomationUpdate
from .base import BaseResource


class AutomationsResource(BaseResource):
    async def create(self, space_id: int, data: AutomationCreate) -> Automation:
        payload = await self._post(
            f"/spaces/{space_id}/automations", json=self._dump(data)
        )
        return self._load(Automation, payload)

    async def list(self, space_id: int) -> list[Automation]:
        data = await self._get(f"/spaces/{space_id}/automations")
        return self._load_list(Automation, data)

    async def update(
        self, space_id: int, automation_uid: str, data: AutomationUpdate
    ) -> Automation:
        payload = await self._patch(
            f"/spaces/{space_id}/automations/{automation_uid}",
            json=self._dump(data),
        )
        return self._load(Automation, payload)

    async def delete(self, space_id: int, automation_uid: str) -> None:
        await self._delete(f"/spaces/{space_id}/automations/{automation_uid}")
