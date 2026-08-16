from __future__ import annotations

from typing import Any

from ..models.board import Lane, LaneCreate, LaneUpdate
from .base import BaseResource


class LanesResource(BaseResource):
    async def list(self, board_id: int, *, condition: int | None = None) -> list[Lane]:
        params: dict[str, Any] = {"condition": condition}
        params = {k: v for k, v in params.items() if v is not None}
        data = await self._get(f"/boards/{board_id}/lanes", params=params)
        return [Lane.model_validate(item) for item in data]

    async def create(self, board_id: int, data: LaneCreate) -> Lane:
        payload = await self._post(
            f"/boards/{board_id}/lanes", json=data.model_dump(exclude_none=True)
        )
        return Lane.model_validate(payload)

    async def update(self, board_id: int, lane_id: int, data: LaneUpdate) -> Lane:
        payload = await self._patch(
            f"/boards/{board_id}/lanes/{lane_id}", json=data.model_dump(exclude_none=True)
        )
        return Lane.model_validate(payload)

    async def delete(self, board_id: int, lane_id: int, *, force: bool | None = None) -> None:
        json = {"force": force} if force is not None else None
        await self._delete(f"/boards/{board_id}/lanes/{lane_id}", json=json)
