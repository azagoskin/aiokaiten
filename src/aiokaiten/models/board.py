from __future__ import annotations

from .base import KaitenModel


class Subcolumn(KaitenModel):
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


class SubcolumnCreate(KaitenModel):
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


class SubcolumnUpdate(KaitenModel):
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


class Column(KaitenModel):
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
    subcolumns: list[Subcolumn] = []


class ColumnCreate(KaitenModel):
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


class ColumnUpdate(KaitenModel):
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


class Lane(KaitenModel):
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


class LaneCreate(KaitenModel):
    title: str
    sort_order: float | None = None
    wip_limit: int | None = None
    wip_limit_type: int | None = None
    """1 = по количеству карточек, 2 = по размеру карточек."""
    last_moved_warning_after_days: int | None = None
    last_moved_warning_after_hours: int | None = None
    last_moved_warning_after_minutes: int | None = None
    row_count: int | None = None


class LaneUpdate(KaitenModel):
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


class Board(KaitenModel):
    id: int
    title: str
    space_id: int | None = None
    description: str | None = None
    external_id: str | None = None
    default_card_type_id: int | None = None
    created: str | None = None
    updated: str | None = None
    columns: list[Column] = []
    lanes: list[Lane] = []


class BoardCreate(KaitenModel):
    title: str
    description: str | None = None
    external_id: str | None = None
    default_card_type_id: int | None = None


class BoardUpdate(KaitenModel):
    title: str | None = None
    description: str | None = None
    default_card_type_id: int | None = None
