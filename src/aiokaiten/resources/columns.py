from __future__ import annotations

from ..models.board import Column, ColumnCreate, ColumnUpdate
from .base import BaseResource


class ColumnsResource(BaseResource):
    async def list(self, board_id: int) -> list[Column]:
        data = await self._get(f"/boards/{board_id}/columns")
        return [Column.model_validate(item) for item in data]

    async def create(self, board_id: int, data: ColumnCreate) -> Column:
        payload = await self._post(
            f"/boards/{board_id}/columns", json=data.model_dump(exclude_none=True)
        )
        return Column.model_validate(payload)

    async def update(self, board_id: int, column_id: int, data: ColumnUpdate) -> Column:
        payload = await self._patch(
            f"/boards/{board_id}/columns/{column_id}", json=data.model_dump(exclude_none=True)
        )
        return Column.model_validate(payload)

    async def delete(self, board_id: int, column_id: int, *, force: bool | None = None) -> None:
        json = {"force": force} if force is not None else None
        await self._delete(f"/boards/{board_id}/columns/{column_id}", json=json)
