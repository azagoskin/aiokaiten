from __future__ import annotations

from typing import Any

from .base import KaitenModel


class CurrentUserBlockedCards(KaitenModel):
    """Ответ ``GET /users/current/blockers``: карточки, заблокированные текущим
    пользователем как блокирующим. Вложенные объекты документированы не полностью, поэтому
    оставлены как есть."""

    blocked_cards: list[dict[str, Any]] = []
    summary: dict[str, Any] | None = None
