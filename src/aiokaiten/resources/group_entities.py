from __future__ import annotations

from ..models.group import (
    GroupEntity,
    GroupEntityCreate,
    GroupEntityListItem,
    GroupEntityUpdate,
)
from .base import BaseResource


class GroupEntitiesResource(BaseResource):
    async def add(self, group_uid: str, data: GroupEntityCreate) -> GroupEntity:
        payload = await self._post(
            f"/company/groups/{group_uid}/entities", json=self._dump(data)
        )
        return self._load(GroupEntity, payload)

    async def list(self, group_uid: str) -> list[GroupEntityListItem]:
        data = await self._get(f"/company/groups/{group_uid}/entities")
        return self._load_list(GroupEntityListItem, data)

    async def update(
        self, group_uid: str, uid: str, data: GroupEntityUpdate
    ) -> GroupEntity:
        payload = await self._patch(
            f"/company/groups/{group_uid}/entities/{uid}",
            json=self._dump(data),
        )
        return self._load(GroupEntity, payload)

    async def remove(self, group_uid: str, uid: str) -> GroupEntity:
        payload = await self._delete(
            f"/company/groups/{group_uid}/entities/{uid}"
        )
        return self._load(GroupEntity, payload)
