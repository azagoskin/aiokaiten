from __future__ import annotations

from .base import KaitenModel


class Tag(KaitenModel):
    id: int
    name: str
    company_id: int | None = None
    color: int | None = None
    archived: bool = False
    created: str | None = None
    updated: str | None = None


class TagCreate(KaitenModel):
    name: str
