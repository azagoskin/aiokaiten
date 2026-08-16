from __future__ import annotations

from typing import Any

from ..models.tree_entity import TreeEntity
from .base import BaseResource


class TreeEntitiesResource(BaseResource):
    async def list(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        parent_entity_uid: str | None = None,
        levels_count: int | None = None,
    ) -> list[TreeEntity]:
        params: dict[str, Any] = {
            "limit": limit,
            "offset": offset,
            "parent_entity_uid": parent_entity_uid,
            "levels_count": levels_count,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = await self._get("/tree-entities", params=params)
        return [TreeEntity.model_validate(item) for item in data]
