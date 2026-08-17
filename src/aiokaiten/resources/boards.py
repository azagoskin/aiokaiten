from __future__ import annotations

from ..models.board import Board, BoardCreate, BoardUpdate
from .base import BaseResource


class BoardsResource(BaseResource):
    async def get(self, board_id: int) -> Board:
        data = await self._get(f"/boards/{board_id}")
        return self._load(Board, data)

    async def get_for_space(self, space_id: int, board_id: int) -> Board:
        """Аналог :meth:`get`, но в рамках конкретного пространства."""
        data = await self._get(f"/spaces/{space_id}/boards/{board_id}")
        return self._load(Board, data)

    async def list_for_space(self, space_id: int) -> list[Board]:
        data = await self._get(f"/spaces/{space_id}/boards")
        return self._load_list(Board, data)

    async def create(self, space_id: int, data: BoardCreate) -> Board:
        payload = await self._post(
            f"/spaces/{space_id}/boards", json=self._dump(data)
        )
        return self._load(Board, payload)

    async def update(
        self, space_id: int, board_id: int, data: BoardUpdate
    ) -> Board:
        payload = await self._patch(
            f"/spaces/{space_id}/boards/{board_id}", json=self._dump(data)
        )
        return self._load(Board, payload)

    async def delete(self, space_id: int, board_id: int) -> None:
        await self._delete(f"/spaces/{space_id}/boards/{board_id}")
