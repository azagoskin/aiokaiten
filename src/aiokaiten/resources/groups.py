from __future__ import annotations

from collections.abc import AsyncIterator
from typing import Any

from ..models.group import Group, GroupCreate, GroupUpdate
from ..pagination import DEFAULT_PAGE_SIZE, paginate
from .base import BaseResource


class GroupsResource(BaseResource):
    async def create(self, data: GroupCreate) -> Group:
        payload = await self._post("/company/groups", json=data.model_dump(exclude_none=True))
        return Group.model_validate(payload)

    async def list(
        self,
        *,
        limit: int = DEFAULT_PAGE_SIZE,
        offset: int = 0,
        with_tree_entities: bool | None = None,
        with_users_count: bool | None = None,
        with_sync_group_attribute: bool | None = None,
        condition: int | None = None,
        query: str | None = None,
    ) -> list[Group]:
        params: dict[str, Any] = {
            "limit": limit,
            "offset": offset,
            "with_tree_entities": with_tree_entities,
            "with_users_count": with_users_count,
            "with_sync_group_attribute": with_sync_group_attribute,
            "condition": condition,
            "query": query,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = await self._get("/company/groups", params=params)
        return [Group.model_validate(item) for item in data]

    def iter_all(
        self, *, page_size: int = DEFAULT_PAGE_SIZE, **filters: Any
    ) -> AsyncIterator[Group]:
        async def fetch_page(offset: int, limit: int) -> list[Group]:
            return await self.list(offset=offset, limit=limit, **filters)

        return paginate(fetch_page, page_size=page_size)

    async def get(self, group_uid: str) -> Group:
        data = await self._get(f"/company/groups/{group_uid}")
        return Group.model_validate(data)

    async def update(self, group_uid: str, data: GroupUpdate) -> Group:
        payload = await self._patch(
            f"/company/groups/{group_uid}", json=data.model_dump(exclude_none=True)
        )
        return Group.model_validate(payload)

    async def delete(self, group_uid: str) -> Group:
        payload = await self._delete(f"/company/groups/{group_uid}")
        return Group.model_validate(payload)
