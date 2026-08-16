from __future__ import annotations

from dataclasses import dataclass


@dataclass(kw_only=True)
class CardBlockerCategory:
    uid: str
    name: str
    color: int | None = None


@dataclass(kw_only=True)
class CardBlockerCategoryCreate:
    name: str
