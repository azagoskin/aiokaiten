from __future__ import annotations

from ..models.board import Subcolumn, SubcolumnCreate, SubcolumnUpdate
from .base import BaseResource


class SubcolumnsResource(BaseResource):
    async def list(self, column_id: int) -> list[Subcolumn]:
        data = await self._get(f"/columns/{column_id}/subcolumns")
        return [Subcolumn.model_validate(item) for item in data]

    async def create(self, column_id: int, data: SubcolumnCreate) -> Subcolumn:
        payload = await self._post(
            f"/columns/{column_id}/subcolumns", json=data.model_dump(exclude_none=True)
        )
        return Subcolumn.model_validate(payload)

    async def update(
        self, column_id: int, subcolumn_id: int, data: SubcolumnUpdate
    ) -> Subcolumn:
        payload = await self._patch(
            f"/columns/{column_id}/subcolumns/{subcolumn_id}",
            json=data.model_dump(exclude_none=True),
        )
        return Subcolumn.model_validate(payload)

    async def delete(
        self, column_id: int, subcolumn_id: int, *, force: bool | None = None
    ) -> None:
        json = {"force": force} if force is not None else None
        await self._delete(f"/columns/{column_id}/subcolumns/{subcolumn_id}", json=json)
