from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(kw_only=True)
class CurrentUserBlockedCards:
    """Ответ ``GET /users/current/blockers``: карточки, заблокированные текущим
    пользователем как блокирующим. Вложенные объекты документированы не полностью, поэтому
    оставлены как есть."""

    blocked_cards: list[dict[str, Any]] = field(default_factory=list)
    summary: dict[str, Any] | None = None
