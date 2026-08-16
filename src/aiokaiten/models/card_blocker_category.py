from __future__ import annotations

from .base import KaitenModel


class CardBlockerCategory(KaitenModel):
    uid: str
    name: str
    color: int | None = None


class CardBlockerCategoryCreate(KaitenModel):
    name: str
