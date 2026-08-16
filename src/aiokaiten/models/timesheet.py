from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class TimeLogEntry:
    id: int
    card_id: int | None = None
    user_id: int | None = None
    role_id: int | None = None
    author_id: int | None = None
    updater_id: int | None = None
    time_spent: int | None = None
    """В минутах."""
    for_date: str | None = None
    comment: str | None = None
    created: str | None = None
    updated: str | None = None
    role: dict[str, Any] | None = None
    user: dict[str, Any] | None = None
    card: dict[str, Any] | None = None
