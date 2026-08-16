from __future__ import annotations

from typing import Any

from .base import KaitenModel


class CardTimeLog(KaitenModel):
    id: int
    card_id: int
    user_id: int | None = None
    role_id: int | None = None
    """Предопределённая роль: -1 = сотрудник."""
    author_id: int | None = None
    updater_id: int | None = None
    time_spent: int
    """Затраченное время в минутах."""
    for_date: str
    comment: str | None = None
    role: dict[str, Any] | None = None
    user: dict[str, Any] | None = None
    author: dict[str, Any] | None = None
    created: str | None = None
    updated: str | None = None


class CardTimeLogCreate(KaitenModel):
    role_id: int
    time_spent: int
    for_date: str
    comment: str | None = None


class CardTimeLogUpdate(KaitenModel):
    role_id: int | None = None
    time_spent: int | None = None
    for_date: str | None = None
    comment: str | None = None
