from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(kw_only=True)
class Subcolumn:
    id: int
    uid: str | None = None
    title: str
    board_id: int | None = None
    column_id: int | None = None
    sort_order: float | None = None
    col_count: int | None = None
    type: int | None = None
    """1 = в очереди, 2 = в работе, 3 = готово."""
    rules: int | None = None
    wip_limit: int | None = None
    wip_limit_type: int | None = None
    archive_after_days: int | None = None
    card_hide_after_days: int | None = None
    months_to_hide_cards: int | None = None
    """Устаревшее поле."""
    locked: str | None = None
    external_id: str | None = None
    default_tags: str | None = None
    last_moved_warning_after_days: int | None = None
    last_moved_warning_after_hours: int | None = None
    last_moved_warning_after_minutes: int | None = None
    created: str | None = None
    updated: str | None = None


@dataclass(kw_only=True)
class SubcolumnCreate:
    title: str
    sort_order: float | None = None
    type: int | None = None
    """1 = в очереди, 2 = в работе, 3 = готово."""
    archive_after_days: int | None = None
    months_to_hide_cards: int | None = None
    """Устаревшее поле."""
    card_hide_after_days: int | None = None
    col_count: int | None = None
    rules: int | None = None
    last_moved_warning_after_minutes: int | None = None
    last_moved_warning_after_hours: int | None = None
    last_moved_warning_after_days: int | None = None


@dataclass(kw_only=True)
class SubcolumnUpdate:
    title: str | None = None
    sort_order: float | None = None
    type: int | None = None
    archive_after_days: int | None = None
    months_to_hide_cards: int | None = None
    card_hide_after_days: int | None = None
    col_count: int | None = None
    rules: int | None = None
    default_tags: str | None = None
    last_moved_warning_after_minutes: int | None = None
    last_moved_warning_after_hours: int | None = None
    last_moved_warning_after_days: int | None = None
    prev_column_id: int | None = None
    next_column_id: int | None = None
    pause_sla: bool | None = None


@dataclass(kw_only=True)
class Column:
    id: int
    title: str
    board_id: int | None = None
    sort_order: float | None = None
    type: int | None = None
    """1 = в очереди, 2 = в работе, 3 = готово."""
    col_count: int | None = None
    """Количество подколонок."""
    uid: str | None = None
    locked: str | None = None
    wip_limit: int | None = None
    wip_limit_type: int | None = None
    """1 = по количеству карточек, 2 = по размеру карточек."""
    rules: int | None = None
    """Битовая маска правил колонки."""
    column_id: int | None = None
    """ID родительской колонки (для подколонок)."""
    archive_after_days: int | None = None
    external_id: str | None = None
    default_tags: str | None = None
    last_moved_warning_after_days: int | None = None
    last_moved_warning_after_hours: int | None = None
    last_moved_warning_after_minutes: int | None = None
    months_to_hide_cards: int | None = None
    """Устаревшее поле, используйте card_hide_after_days."""
    card_hide_after_days: int | None = None
    pause_sla: bool | None = None
    created: str | None = None
    updated: str | None = None
    subcolumns: list[Subcolumn] = field(default_factory=list)


@dataclass(kw_only=True)
class ColumnCreate:
    title: str
    sort_order: float | None = None
    type: int | None = None
    """1 = в очереди, 2 = в работе, 3 = готово."""
    last_moved_warning_after_days: int | None = None
    last_moved_warning_after_hours: int | None = None
    last_moved_warning_after_minutes: int | None = None
    wip_limit: int | None = None
    wip_limit_type: int | None = None
    """1 = по количеству карточек, 2 = по размеру карточек."""
    col_count: int | None = None
    archive_after_days: int | None = None
    months_to_hide_cards: int | None = None
    """Устаревшее поле."""
    card_hide_after_days: int | None = None
    rules: int | None = None


@dataclass(kw_only=True)
class ColumnUpdate:
    title: str | None = None
    sort_order: float | None = None
    type: int | None = None
    wip_limit: int | None = None
    wip_limit_type: int | None = None
    last_moved_warning_after_days: int | None = None
    last_moved_warning_after_hours: int | None = None
    last_moved_warning_after_minutes: int | None = None
    col_count: int | None = None
    archive_after_days: int | None = None
    card_hide_after_days: int | None = None
    rules: int | None = None
    default_tags: str | None = None
    prev_column_id: int | None = None
    next_column_id: int | None = None
    pause_sla: bool | None = None


@dataclass(kw_only=True)
class Lane:
    id: int
    title: str
    board_id: int | None = None
    sort_order: float | None = None
    default: bool = False
    uid: str | None = None
    locked: str | None = None
    row_count: int | None = None
    """Высота дорожки."""
    wip_limit: int | None = None
    wip_limit_type: int | None = None
    """1 = по количеству карточек, 2 = по размеру карточек."""
    default_card_type_id: int | None = None
    external_id: str | None = None
    default_tags: str | None = None
    last_moved_warning_after_days: int | None = None
    last_moved_warning_after_hours: int | None = None
    last_moved_warning_after_minutes: int | None = None
    condition: int | None = None
    """1 = активна, 2 = в архиве, 3 = удалена."""
    created: str | None = None
    updated: str | None = None


@dataclass(kw_only=True)
class LaneCreate:
    title: str
    sort_order: float | None = None
    wip_limit: int | None = None
    wip_limit_type: int | None = None
    """1 = по количеству карточек, 2 = по размеру карточек."""
    last_moved_warning_after_days: int | None = None
    last_moved_warning_after_hours: int | None = None
    last_moved_warning_after_minutes: int | None = None
    row_count: int | None = None


@dataclass(kw_only=True)
class LaneUpdate:
    title: str | None = None
    sort_order: float | None = None
    wip_limit: int | None = None
    wip_limit_type: int | None = None
    last_moved_warning_after_days: int | None = None
    last_moved_warning_after_hours: int | None = None
    last_moved_warning_after_minutes: int | None = None
    row_count: int | None = None
    default_tags: str | None = None
    default_card_type_id: int | None = None
    condition: int | None = None
    """1 = активна, 2 = в архиве, 3 = удалена."""


@dataclass(kw_only=True)
class Board:
    id: int
    title: str
    space_id: int | None = None
    description: str | None = None
    external_id: str | None = None
    default_card_type_id: int | None = None
    created: str | None = None
    updated: str | None = None
    columns: list[Column] = field(default_factory=list)
    lanes: list[Lane] = field(default_factory=list)
    cards: list[dict[str, Any]] = field(default_factory=list)
    top: int | None = None
    """Y-координата доски на пространстве."""
    left: int | None = None
    """X-координата доски на пространстве."""
    sort_order: float | None = None
    type: int | None = None
    """1 = доска с координатами (top, left), 5 = закреплена в сайдбаре пространства."""
    default_tags: str | None = None
    email_key: str | None = None
    cell_wip_limits: list[dict[str, Any]] = field(default_factory=list)
    card_properties: list[dict[str, Any]] = field(default_factory=list)
    move_parents_to_done: bool = False
    first_image_is_cover: bool = False
    reset_lane_spent_time: bool = False
    backward_moves_enabled: bool = False
    hide_done_policies: bool = False
    hide_done_policies_in_done_column: bool = False
    automove_cards: bool = False
    auto_assign_enabled: bool = False


@dataclass(kw_only=True)
class BoardCreate:
    title: str
    description: str | None = None
    external_id: str | None = None
    default_card_type_id: int | None = None


@dataclass(kw_only=True)
class BoardUpdate:
    title: str | None = None
    description: str | None = None
    default_card_type_id: int | None = None
