from __future__ import annotations

from collections.abc import AsyncIterator
from typing import Any

from ..models.tag import Tag, TagCreate
from ..pagination import DEFAULT_PAGE_SIZE, paginate
from .base import BaseResource


class TagsResource(BaseResource):
    async def create(self, data: TagCreate) -> Tag:
        payload = await self._post("/tags", json=data.model_dump(exclude_none=True))
        return Tag.model_validate(payload)

    async def list(
        self,
        *,
        limit: int = DEFAULT_PAGE_SIZE,
        offset: int = 0,
        space_id: int | None = None,
        ids: str | None = None,  # список ID через запятую
        query: str | None = None,
        **extra_filters: Any,
    ) -> list[Tag]:
        params: dict[str, Any] = {
            "limit": limit,
            "offset": offset,
            "space_id": space_id,
            "ids": ids,
            "query": query,
            **extra_filters,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = await self._get("/tags", params=params)
        return [Tag.model_validate(item) for item in data]

    def iter_all(
        self, *, page_size: int = DEFAULT_PAGE_SIZE, **filters: Any
    ) -> AsyncIterator[Tag]:
        async def fetch_page(offset: int, limit: int) -> list[Tag]:
            return await self.list(offset=offset, limit=limit, **filters)

        return paginate(fetch_page, page_size=page_size)
