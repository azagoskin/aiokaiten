from __future__ import annotations

from collections.abc import AsyncIterator
from typing import Any

from ..models.card import (
    Card,
    CardBaseline,
    CardBatchUpdate,
    CardBatchUpdateJob,
    CardCreate,
    CardLocationHistoryEntry,
    CardUpdate,
)
from ..pagination import DEFAULT_PAGE_SIZE, paginate
from .base import BaseResource


class CardsResource(BaseResource):
    async def get(self, card_id: int) -> Card:
        data = await self._get(f"/cards/{card_id}")
        return Card.model_validate(data)

    async def create(self, data: CardCreate) -> Card:
        payload = await self._post("/cards", json=data.model_dump(exclude_none=True))
        return Card.model_validate(payload)

    async def update(self, card_id: int, data: CardUpdate) -> Card:
        payload = await self._patch(f"/cards/{card_id}", json=data.model_dump(exclude_none=True))
        return Card.model_validate(payload)

    async def delete(self, card_id: int) -> None:
        await self._delete(f"/cards/{card_id}")

    async def move(self, card_id: int, *, column_id: int, lane_id: int | None = None) -> Card:
        json: dict[str, Any] = {"column_id": column_id}
        if lane_id is not None:
            json["lane_id"] = lane_id
        payload = await self._patch(f"/cards/{card_id}", json=json)
        return Card.model_validate(payload)

    async def batch_update(self, data: CardBatchUpdate) -> CardBatchUpdateJob:
        """Массово обновляет карточки, подходящие под фильтр. Выполняется асинхронно на
        стороне Kaiten — в ответ приходит только ID фоновой задачи."""
        payload = await self._transport.request(
            "PATCH", "/cards", json=data.model_dump(exclude_none=True)
        )
        return CardBatchUpdateJob.model_validate(payload)

    async def location_history(self, card_id: int) -> list[CardLocationHistoryEntry]:
        data = await self._get(f"/cards/{card_id}/location-history")
        return [CardLocationHistoryEntry.model_validate(item) for item in data]

    async def baselines(self, card_id: int) -> list[CardBaseline]:
        data = await self._get(f"/cards/{card_id}/baselines")
        return [CardBaseline.model_validate(item) for item in data]

    # NB: методы ниже объявлены последними, потому что их имя (`list`) иначе перекрыло бы
    # встроенный `list` для любой аннотации на уровне тела класса, написанной после них.
    async def list(
        self,
        *,
        limit: int = DEFAULT_PAGE_SIZE,
        offset: int = 0,
        board_id: int | None = None,
        space_id: int | None = None,
        column_id: int | None = None,
        lane_id: int | None = None,
        archived: bool | None = None,
        query: str | None = None,
        **extra_filters: Any,
    ) -> list[Card]:
        params: dict[str, Any] = {
            "limit": limit,
            "offset": offset,
            "board_id": board_id,
            "space_id": space_id,
            "column_id": column_id,
            "lane_id": lane_id,
            "archived": archived,
            "query": query,
            **extra_filters,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = await self._get("/cards", params=params)
        return [Card.model_validate(item) for item in data]

    def iter_all(
        self, *, page_size: int = DEFAULT_PAGE_SIZE, **filters: Any
    ) -> AsyncIterator[Card]:
        async def fetch_page(offset: int, limit: int) -> list[Card]:
            return await self.list(offset=offset, limit=limit, **filters)

        return paginate(fetch_page, page_size=page_size)
