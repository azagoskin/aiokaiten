from __future__ import annotations

from typing import Any

from .base import KaitenModel


class CardBlocker(KaitenModel):
    id: int
    uid: str | None = None
    card_id: int
    blocker_id: int | None = None
    """ID пользователя, установившего блокировку."""
    blocker_card_id: int | None = None
    blocker_card_title: str | None = None
    reason: str | None = None
    released: bool = False
    released_by_id: int | None = None
    due_date: str | None = None
    due_date_time_present: bool = False
    created: str | None = None
    updated: str | None = None
    blocked_card: dict[str, Any] | None = None
    blocker: dict[str, Any] | None = None
    card: dict[str, Any] | None = None


class CardBlockerCreate(KaitenModel):
    reason: str | None = None
    blocker_card_id: int | None = None


class CardBlockerUpdate(KaitenModel):
    reason: str | None = None
    blocker_card_id: int | None = None
    due_date: str | None = None
    due_date_time_present: bool | None = None
