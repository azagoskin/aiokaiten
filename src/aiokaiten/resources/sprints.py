from __future__ import annotations

from typing import Any

from ..models.sprint import Sprint, SprintSummary
from .base import BaseResource


class SprintsResource(BaseResource):
    async def get(
        self, sprint_id: int, *, exclude_deleted_cards: bool | None = None
    ) -> SprintSummary:
        params: dict[str, Any] = {
            "exclude_deleted_cards": exclude_deleted_cards
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = await self._get(f"/sprints/{sprint_id}", params=params)
        return self._load(SprintSummary, data)

    async def list(
        self,
        *,
        active: bool | None = None,
        limit: int | None = None,
        offset: int | None = None,
    ) -> list[Sprint]:
        params: dict[str, Any] = {
            "active": active,
            "limit": limit,
            "offset": offset,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = await self._get("/sprints", params=params)
        return self._load_list(Sprint, data)
