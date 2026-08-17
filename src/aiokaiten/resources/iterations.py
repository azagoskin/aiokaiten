from __future__ import annotations

from collections.abc import AsyncIterator
from typing import Any

from ..models.iteration import (
    Iteration,
    IterationCard,
    IterationCreate,
    IterationUpdate,
)
from ..pagination import DEFAULT_PAGE_SIZE, paginate
from .base import BaseResource


class IterationsResource(BaseResource):
    """Итерации (спринты) внутри пространства. API помечен как
    BETA — формат может измениться."""

    async def get(self, space_uid: str, iteration_id: str) -> Iteration:
        data = await self._get(f"/spaces/{space_uid}/iterations/{iteration_id}")
        return self._load(Iteration, data)

    async def create(self, space_uid: str, data: IterationCreate) -> Iteration:
        payload = await self._post(
            f"/spaces/{space_uid}/iterations", json=self._dump(data)
        )
        return self._load(Iteration, payload)

    async def update(
        self, space_uid: str, iteration_id: str, data: IterationUpdate
    ) -> Iteration:
        payload = await self._patch(
            f"/spaces/{space_uid}/iterations/{iteration_id}",
            json=self._dump(data),
        )
        return self._load(Iteration, payload)

    async def delete(
        self,
        space_uid: str,
        iteration_id: str,
        *,
        new_iteration_id: str | None = None,
    ) -> Iteration:
        json = (
            {"new_iteration_id": new_iteration_id}
            if new_iteration_id is not None
            else None
        )
        payload = await self._delete(
            f"/spaces/{space_uid}/iterations/{iteration_id}", json=json
        )
        return self._load(Iteration, payload)

    async def list_cards(
        self, space_uid: str, iteration_id: str, *, status: str | None = None
    ) -> list[IterationCard]:
        """``status`` — ``"active"`` или ``"removed"``; без
        фильтра возвращаются оба."""
        params = {"status": status} if status is not None else None
        data = await self._get(
            f"/spaces/{space_uid}/iterations/{iteration_id}/cards",
            params=params,
        )
        return self._load_list(IterationCard, data)

    async def add_card(
        self, space_uid: str, iteration_id: str, card_uid: str
    ) -> IterationCard:
        payload = await self._post(
            f"/spaces/{space_uid}/iterations/{iteration_id}/cards",
            json={"card_uid": card_uid},
        )
        return self._load(IterationCard, payload)

    async def remove_card(
        self, space_uid: str, iteration_id: str, card_uid: str
    ) -> IterationCard:
        payload = await self._delete(
            f"/spaces/{space_uid}/iterations/{iteration_id}/cards/{card_uid}"
        )
        return self._load(IterationCard, payload)

    async def card_history(self, card_uid: str) -> list[IterationCard]:
        data = await self._get(f"/cards/{card_uid}/iterations-history")
        return self._load_list(IterationCard, data)

    # NB: методы ниже объявлены последними, потому что их имя
    # (`list`) иначе перекрыло бы встроенный `list` для любой
    # аннотации на уровне тела класса, написанной после них.
    async def list(
        self,
        space_uid: str,
        *,
        status: str | None = None,
        with_data: str | None = None,
        limit: int = DEFAULT_PAGE_SIZE,
        offset: int = 0,
        order: str | None = None,
    ) -> list[Iteration]:
        params: dict[str, Any] = {
            "status": status,
            "with_data": with_data,
            "limit": limit,
            "offset": offset,
            "order": order,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = await self._get(f"/spaces/{space_uid}/iterations", params=params)
        return self._load_list(Iteration, data)

    def iter_all(
        self,
        space_uid: str,
        *,
        page_size: int = DEFAULT_PAGE_SIZE,
        **filters: Any,
    ) -> AsyncIterator[Iteration]:
        async def fetch_page(offset: int, limit: int) -> list[Iteration]:
            return await self.list(
                space_uid, offset=offset, limit=limit, **filters
            )

        return paginate(fetch_page, page_size=page_size)
