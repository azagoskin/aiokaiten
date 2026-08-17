from __future__ import annotations

from ..models.card_member import CardMember
from .base import BaseResource


class CardMembersResource(BaseResource):
    async def list(self, card_id: int) -> list[CardMember]:
        data = await self._get(f"/cards/{card_id}/members")
        return self._load_list(CardMember, data)

    async def add(self, card_id: int, *, user_id: int) -> CardMember:
        payload = await self._post(
            f"/cards/{card_id}/members", json={"user_id": user_id}
        )
        return self._load(CardMember, payload)

    async def update_role(
        self, card_id: int, user_id: int, *, type: int = 2
    ) -> CardMember:
        """Меняет роль участника карточки. Единственное
        документированное значение ``type`` — 2 (сделать
        ответственным)."""
        payload = await self._patch(
            f"/cards/{card_id}/members/{user_id}", json={"type": type}
        )
        return self._load(CardMember, payload)

    async def remove(self, card_id: int, user_id: int) -> None:
        await self._delete(f"/cards/{card_id}/members/{user_id}")
