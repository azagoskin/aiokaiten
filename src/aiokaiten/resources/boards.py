from __future__ import annotations

from ..models.board import Board, BoardCreate, BoardUpdate
from .base import BaseResource


class BoardsResource(BaseResource):
    async def get(self, board_id: int) -> Board:
        data = await self._get(f"/boards/{board_id}")
        return Board.model_validate(data)

    async def list_for_space(self, space_id: int) -> list[Board]:
        data = await self._get(f"/spaces/{space_id}/boards")
        return [Board.model_validate(item) for item in data]

    async def create(self, space_id: int, data: BoardCreate) -> Board:
        payload = await self._post(
            f"/spaces/{space_id}/boards", json=data.model_dump(exclude_none=True)
        )
        return Board.model_validate(payload)

    async def update(self, board_id: int, data: BoardUpdate) -> Board:
        payload = await self._patch(f"/boards/{board_id}", json=data.model_dump(exclude_none=True))
        return Board.model_validate(payload)

    async def delete(self, board_id: int) -> None:
        await self._delete(f"/boards/{board_id}")
