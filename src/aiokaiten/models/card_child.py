from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(kw_only=True)
class CardChild:
    id: int
    title: str
    description: str | None = None
    description_filled: bool = False
    fifo_order: int | None = None
    state: int | None = None
    """1 = в очереди, 2 = в работе, 3 = готово."""
    condition: int | None = None
    """1 = активна, 2 = в архиве."""
    archived: bool = False
    asap: bool = False
    expires_later: bool = False
    due_date: str | None = None
    due_date_time_present: bool = False
    created: str | None = None
    updated: str | None = None
    version: int | None = None
    updater_id: int | None = None
    board_id: int | None = None
    space_id: int | None = None
    column_id: int | None = None
    lane_id: int | None = None
    sprint_id: int | None = None
    owner_id: int | None = None
    type_id: int | None = None
    service_id: int | None = None
    parent_card_id: int | None = None
    card_id: int | None = None
    depends_on_card_id: int | None = None
    parents_count: int = 0
    children_count: int | None = None
    children_done: int = 0
    goals_total: int = 0
    goals_done: int = 0
    parent_checklist_ids: list[int] = field(default_factory=list)
    blocking_card: bool = False
    blocked: bool = False
    size: float | None = None
    size_unit: str | None = None
    size_text: str | None = None
    time_spent_sum: int | None = None
    time_blocked_sum: int | None = None
    children_number_properties_sum: dict[str, Any] | None = None
    estimate_workload: float | None = None
    external_id: str | None = None
    comments_total: int = 0
    comment_last_added_at: str | None = None
    public: bool = False
    share_id: str | None = None
    share_settings: dict[str, Any] | None = None
    external_user_emails: str | None = None
    has_access_to_space: bool = True
    properties: dict[str, Any] | None = None
    owner: dict[str, Any] | None = None
    type: dict[str, Any] | None = None
    board: dict[str, Any] | None = None
    column: dict[str, Any] | None = None
    lane: dict[str, Any] | None = None
    path_data: dict[str, Any] | None = None
    """Путь до карточки: пространство, доска, колонка, дорожка и т.д."""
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
    sd_new_comment: bool = False
