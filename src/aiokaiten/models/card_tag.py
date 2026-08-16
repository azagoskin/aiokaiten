from __future__ import annotations

from dataclasses import dataclass


@dataclass(kw_only=True)
class CardTag:
    id: int
    name: str
    color: int | None = None
    company_id: int | None = None
    archived: bool = False
    card_id: int | None = None
    tag_id: int | None = None
    created: str | None = None
    updated: str | None = None


@dataclass(kw_only=True)
class CardTagCreate:
    name: str
