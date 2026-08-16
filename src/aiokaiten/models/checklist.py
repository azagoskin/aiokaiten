from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(kw_only=True)
class ChecklistCard:
    """Карточка, содержащая указанный чек-лист (см. ``ChecklistsResource.cards``)."""

    id: int
    title: str
    description: str | None = None
    description_filled: bool = False
    created: str | None = None
    updated: str | None = None
    archived: bool = False
    asap: bool = False
    expires_later: bool = False
    state: int | None = None
    """1 = в очереди, 2 = в работе, 3 = готово."""
    condition: int | None = None
    """1 = активна, 2 = в архиве, 3 = удалена."""
    due_date: str | None = None
    due_date_time_present: bool = False
    completed_on_time: bool | None = None
    completed_at: str | None = None
    last_moved_at: str | None = None
    lane_changed_at: str | None = None
    column_changed_at: str | None = None
    first_moved_to_in_progress_at: str | None = None
    last_moved_to_done_at: str | None = None
    planned_start: str | None = None
    planned_end: str | None = None
    counters_recalculated_at: str | None = None
    parents_count: int = 0
    children_count: int = 0
    children_done: int = 0
    goals_total: int = 0
    goals_done: int = 0
    parents_ids: list[int] = field(default_factory=list)
    children_ids: list[int] = field(default_factory=list)
    parent_checklist_ids: list[int] = field(default_factory=list)
    blocking_card: bool = False
    blocked: bool = False
    time_spent_sum: float | None = None
    time_blocked_sum: float | None = None
    children_number_properties_sum: dict[str, Any] | None = None
    size: float | None = None
    size_unit: str | None = None
    size_text: str | None = None
    fifo_order: float | None = None
    version: int | None = None
    updater_id: int | None = None
    board_id: int | None = None
    column_id: int | None = None
    lane_id: int | None = None
    owner_id: int | None = None
    type_id: int | None = None
    sprint_id: int | None = None
    service_id: int | None = None
    import_id: int | None = None
    properties: dict[str, Any] | None = None
    tags_ids: list[int] = field(default_factory=list)
    external_id: str | None = None
    external_user_emails: str | None = None
    comments_total: int = 0
    comment_last_added_at: str | None = None
    public: bool = False
    sd_new_comment: bool = False
    share_id: str | None = None
    share_settings: dict[str, Any] | None = None
    path_data: dict[str, Any] | None = None
    space_id: int | None = None
    has_access_to_space: bool = True


@dataclass(kw_only=True)
class ChecklistItem:
    id: int
    text: str
    sort_order: float | None = None
    checked: bool = False
    checker_id: int | None = None
    user_id: int | None = None
    checked_at: str | None = None
    responsible_id: int | None = None
    deleted: bool = False
    due_date: str | None = None
    created: str | None = None
    updated: str | None = None


@dataclass(kw_only=True)
class ChecklistItemCreate:
    text: str
    sort_order: float | None = None
    checked: bool | None = None
    due_date: str | None = None
    responsible_id: int | None = None


@dataclass(kw_only=True)
class ChecklistItemUpdate:
    text: str | None = None
    sort_order: float | None = None
    checklist_id: int | None = None
    """ID чек-листа, в который нужно перенести пункт."""
    checked: bool | None = None
    due_date: str | None = None
    responsible_id: int | None = None
    """None удаляет назначение ответственного."""
