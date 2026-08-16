from __future__ import annotations

from dataclasses import dataclass


@dataclass(kw_only=True)
class CardFile:
    id: int
    name: str | None = None
    size: int | None = None
    card_id: int | None = None
    author_id: int | None = None
    type: int | None = None
    """Тип файла: 1-8, 11 = с ограниченным доступом."""
    url: str | None = None
    card_cover: bool = False
    external: bool = False
    deleted: bool = False
    sort_order: float | None = None
    comment_id: int | None = None
    created: str | None = None
    updated: str | None = None
