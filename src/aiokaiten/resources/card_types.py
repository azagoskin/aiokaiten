from __future__ import annotations

from typing import Any

from ..models.card_type import CardType, CardTypeCreate, CardTypeUpdate
from .base import BaseResource


class CardTypesResource(BaseResource):
    async def create(self, data: CardTypeCreate) -> CardType:
        payload = await self._post("/card-types", json=self._dump(data))
        return self._load(CardType, payload)

    async def list(
        self, *, limit: int | None = None, offset: int | None = None
    ) -> list[CardType]:
        params: dict[str, Any] = {"limit": limit, "offset": offset}
        params = {k: v for k, v in params.items() if v is not None}
        data = await self._get("/card-types", params=params)
        return self._load_list(CardType, data)

    async def get(self, type_id: int) -> CardType:
        data = await self._get(f"/card-types/{type_id}")
        return self._load(CardType, data)

    async def update(self, type_id: int, data: CardTypeUpdate) -> CardType:
        payload = await self._patch(
            f"/card-types/{type_id}", json=self._dump(data)
        )
        return self._load(CardType, payload)

    async def delete(self, type_id: int, *, replace_type_id: int) -> CardType:
        """Удаляет тип карточки, переносит все карточки этого
        типа на ``replace_type_id``."""
        payload = await self._delete(
            f"/card-types/{type_id}", json={"replace_type_id": replace_type_id}
        )
        return self._load(CardType, payload)
