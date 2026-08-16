from __future__ import annotations

from .base import KaitenModel


class CardTag(KaitenModel):
    id: int
    name: str
    color: int | None = None
    company_id: int | None = None
    archived: bool = False
    card_id: int | None = None
    tag_id: int | None = None
    created: str | None = None
    updated: str | None = None


class CardTagCreate(KaitenModel):
    name: str
