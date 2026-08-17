from __future__ import annotations

from typing import Any

from ..models.card_comment import (
    CardComment,
    CardCommentCreate,
    CardCommentUpdate,
)
from .base import BaseResource


class CardCommentsResource(BaseResource):
    async def add(
        self,
        card_id: int,
        data: CardCommentCreate,
        *,
        files: dict[str, Any] | None = None,
    ) -> CardComment:
        """``files`` — вложения к комментарию
        (``multipart/form-data``); без них уходит обычный JSON."""
        if files:
            payload = await self._post(
                f"/cards/{card_id}/comments",
                data=self._dump(data),
                files=files,
            )
        else:
            payload = await self._post(
                f"/cards/{card_id}/comments", json=self._dump(data)
            )
        return self._load(CardComment, payload)

    async def list(self, card_id: int) -> list[CardComment]:
        data = await self._get(f"/cards/{card_id}/comments")
        return self._load_list(CardComment, data)

    async def update(
        self, card_id: int, comment_id: int, data: CardCommentUpdate
    ) -> CardComment:
        payload = await self._patch(
            f"/cards/{card_id}/comments/{comment_id}", json=self._dump(data)
        )
        return self._load(CardComment, payload)

    async def remove(self, card_id: int, comment_id: int) -> None:
        await self._delete(f"/cards/{card_id}/comments/{comment_id}")
