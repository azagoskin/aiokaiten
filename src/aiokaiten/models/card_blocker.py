from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CardBlocker:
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


@dataclass(kw_only=True)
class CardBlockerCreate:
    reason: str | None = None
    blocker_card_id: int | None = None


@dataclass(kw_only=True)
class CardBlockerUpdate:
    reason: str | None = None
    blocker_card_id: int | None = None
    due_date: str | None = None
    due_date_time_present: bool | None = None
