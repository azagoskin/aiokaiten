from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(kw_only=True)
class Sprint:
    id: int
    uid: str | None = None
    board_id: int | None = None
    title: str | None = None
    goal: str | None = None
    active: bool = False
    committed: int | None = None
    children_committed: int | None = None
    velocity: float | None = None
    velocity_details: dict[str, Any] | None = None
    children_velocity: float | None = None
    children_velocity_details: dict[str, Any] | None = None
    creator_id: int | None = None
    updater_id: int | None = None
    start_date: str | None = None
    finish_date: str | None = None
    actual_finish_date: str | None = None
    created: str | None = None
    updated: str | None = None
    archived: bool = False


@dataclass(kw_only=True)
class SprintSummary(Sprint):
    cards: list[dict[str, Any]] = field(default_factory=list)
    card_updates: list[dict[str, Any]] = field(
        default_factory=list, metadata={"data_key": "cardUpdates"}
    )
    """История версий и состояний карточек за время спринта."""
    custom_properties: list[dict[str, Any]] = field(
        default_factory=list, metadata={"data_key": "customProperties"}
    )
