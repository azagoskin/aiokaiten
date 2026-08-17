from __future__ import annotations

from typing import Any

from ..models.user import User
from .base import BaseResource


class CardBlockerUsersResource(BaseResource):
    """Пользователи, привязанные к конкретной блокировке
    (``blocker_id``) — те, кто отвечает за снятие блока.
    Не привязаны к ``card_id`` напрямую."""

    async def add(self, blocker_id: int, user_id: int) -> User:
        payload = await self._post(
            f"/blockers/{blocker_id}/users", json={"user_id": user_id}
        )
        return self._load(User, payload)

    async def list_for_current_user(self) -> list[dict[str, Any]]:
        """Карточки, заблокированные текущим пользователем
        (не привязано к card_id).

        Спецификация документирует ответ как объект-обёртку
        (``{blocked_cards: [...], summary: {...}}``), но рабочий
        сервер реально отдаёт голый список — см. README.md, раздел
        о расхождениях со спецификацией. Форма элементов списка
        нигде не подтверждена реальными данными, поэтому
        возвращаем их как есть, без модели.
        """
        data: list[dict[str, Any]] = await self._get("/users/current/blockers")
        return data

    async def remove(self, blocker_id: int, user_id: int) -> None:
        await self._delete(f"/blockers/{blocker_id}/users/{user_id}")

    # NB: объявлен последним, потому что его имя (`list`) иначе
    # перекрыло бы встроенный `list` для любой аннотации на
    # уровне тела класса, написанной после него.
    async def list(self, blocker_id: int) -> list[User]:
        data = await self._get(f"/blockers/{blocker_id}/users")
        return self._load_list(User, data)
