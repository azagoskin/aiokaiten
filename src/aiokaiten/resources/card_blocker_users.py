from __future__ import annotations

from ..models.card_blocker_user import CurrentUserBlockedCards
from ..models.user import User
from .base import BaseResource


class CardBlockerUsersResource(BaseResource):
    """Пользователи, привязанные к конкретной блокировке (``blocker_id``) — те, кто
    отвечает за снятие блока. Не привязаны к ``card_id`` напрямую."""

    async def add(self, blocker_id: int, user_id: int) -> User:
        payload = await self._post(f"/blockers/{blocker_id}/users", json={"user_id": user_id})
        return self._load(User, payload)

    async def list(self, blocker_id: int) -> list[User]:
        data = await self._get(f"/blockers/{blocker_id}/users")
        return self._load_list(User, data)

    async def list_for_current_user(self) -> CurrentUserBlockedCards:
        """Карточки, заблокированные текущим пользователем (не привязано к card_id)."""
        data = await self._get("/users/current/blockers")
        return self._load(CurrentUserBlockedCards, data)

    async def remove(self, blocker_id: int, user_id: int) -> None:
        await self._delete(f"/blockers/{blocker_id}/users/{user_id}")
