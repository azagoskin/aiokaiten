from __future__ import annotations

from dataclasses import dataclass


@dataclass(kw_only=True)
class Tag:
    id: int
    name: str
    company_id: int | None = None
    color: int | None = None
    archived: bool = False
    created: str | None = None
    updated: str | None = None


@dataclass(kw_only=True)
class TagCreate:
    name: str
