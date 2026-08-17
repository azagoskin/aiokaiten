from __future__ import annotations

from ..models.space import Space, SpaceCreate, SpaceUpdate
from .base import BaseResource


class SpacesResource(BaseResource):
    async def get(self, space_id: int) -> Space:
        data = await self._get(f"/spaces/{space_id}")
        return self._load(Space, data)

    async def list(self) -> list[Space]:
        data = await self._get("/spaces")
        return self._load_list(Space, data)

    async def create(self, data: SpaceCreate) -> Space:
        payload = await self._post("/spaces", json=self._dump(data))
        return self._load(Space, payload)

    async def update(self, space_id: int, data: SpaceUpdate) -> Space:
        payload = await self._patch(
            f"/spaces/{space_id}", json=self._dump(data)
        )
        return self._load(Space, payload)

    async def delete(self, space_id: int) -> None:
        await self._delete(f"/spaces/{space_id}")
