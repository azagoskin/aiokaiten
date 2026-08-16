from __future__ import annotations

from ..models.group import GroupEntity, GroupEntityCreate, GroupEntityListItem, GroupEntityUpdate
from .base import BaseResource


class GroupEntitiesResource(BaseResource):
    async def add(self, group_uid: str, data: GroupEntityCreate) -> GroupEntity:
        payload = await self._post(
            f"/company/groups/{group_uid}/entities", json=data.model_dump(exclude_none=True)
        )
        return GroupEntity.model_validate(payload)

    async def list(self, group_uid: str) -> list[GroupEntityListItem]:
        data = await self._get(f"/company/groups/{group_uid}/entities")
        return [GroupEntityListItem.model_validate(item) for item in data]

    async def update(self, group_uid: str, uid: str, data: GroupEntityUpdate) -> GroupEntity:
        payload = await self._patch(
            f"/company/groups/{group_uid}/entities/{uid}",
            json=data.model_dump(exclude_none=True),
        )
        return GroupEntity.model_validate(payload)

    async def remove(self, group_uid: str, uid: str) -> GroupEntity:
        payload = await self._delete(f"/company/groups/{group_uid}/entities/{uid}")
        return GroupEntity.model_validate(payload)
