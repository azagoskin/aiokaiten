from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CardChild:
    id: int
    title: str
    description: str | None = None
    state: int | None = None
    """1 = в очереди, 2 = в работе, 3 = готово."""
    condition: int | None = None
    """1 = активна, 2 = в архиве."""
    archived: bool = False
    asap: bool = False
    due_date: str | None = None
    created: str | None = None
    updated: str | None = None
    board_id: int | None = None
    column_id: int | None = None
    lane_id: int | None = None
    sprint_id: int | None = None
    owner_id: int | None = None
    type_id: int | None = None
    parent_card_id: int | None = None
    card_id: int | None = None
    children_count: int | None = None
    properties: dict[str, Any] | None = None
    owner: dict[str, Any] | None = None
    type: dict[str, Any] | None = None
    board: dict[str, Any] | None = None
    column: dict[str, Any] | None = None
    lane: dict[str, Any] | None = None
