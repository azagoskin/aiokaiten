from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(kw_only=True)
class Card:
    id: int
    uid: str | None = None
    title: str
    description: str | None = None
    description_filled: bool = False
    board_id: int
    column_id: int | None = None
    lane_id: int | None = None
    owner_id: int | None = None
    responsible_id: int | None = None
    type_id: int | None = None
    state: int | None = None
    """1 = в очереди, 2 = в работе, 3 = готово."""
    condition: int | None = None
    """1 = активна, 2 = в архиве."""
    archived: bool = False
    asap: bool = False
    expires_later: bool = False
    sort_order: float | None = None
    fifo_order: int | None = None
    due_date: str | None = None
    due_date_time_present: bool = False
    created: str | None = None
    updated: str | None = None
    version: int | None = None
    updater_id: int | None = None
    size: float | None = None
    size_unit: str | None = None
    size_text: str | None = None
    estimate_workload: float | None = None
    external_id: str | None = None
    import_id: int | None = None
    service_id: int | None = None
    sprint_id: int | None = None
    milestone_id: int | None = None
    tag_ids: list[int] = field(default_factory=list)
    tags: list[dict[str, Any]] = field(default_factory=list)
    blocking_card: bool = False
    blocked: bool = False
    blocked_at: str | None = None
    blocker_id: int | None = None
    blocker: dict[str, Any] | None = None
    block_reason: str | None = None
    blockers: list[dict[str, Any]] = field(default_factory=list)
    has_blocked_children: bool = False
    parents_count: int = 0
    children_count: int = 0
    children_done: int = 0
    goals_total: int = 0
    goals_done: int = 0
    parent_checklist_ids: list[int] = field(default_factory=list)
    parents_ids: list[int] = field(default_factory=list)
    children_ids: list[int] = field(default_factory=list)
    parents: list[dict[str, Any]] = field(default_factory=list)
    children: list[dict[str, Any]] = field(default_factory=list)
    checklists: list[dict[str, Any]] = field(default_factory=list)
    time_spent_sum: int | None = None
    """Суммарно потраченное время, в минутах."""
    time_blocked_sum: int | None = None
    """Суммарное время в блокировке, в минутах."""
    children_number_properties_sum: dict[str, Any] | None = None
    comments_total: int = 0
    comment_last_added_at: str | None = None
    public: bool = False
    share_id: str | None = None
    share_settings: dict[str, Any] | None = None
    external_user_emails: str | None = None
    source: str | None = None
    """Источник: app, api, email, telegram, slack, webhook, import, schedule, automation."""
    properties: dict[str, Any] | None = None
    owner: dict[str, Any] | None = None
    type: dict[str, Any] | None = None
    board: dict[str, Any] | None = None
    column: dict[str, Any] | None = None
    lane: dict[str, Any] | None = None
    members: list[dict[str, Any]] = field(default_factory=list)
    slas: list[dict[str, Any]] = field(default_factory=list)
    external_links: list[dict[str, Any]] = field(default_factory=list)
    files: list[dict[str, Any]] = field(default_factory=list)
    path_data: dict[str, Any] | None = None
    """Путь до карточки: пространство, доска, колонка, дорожка и т.д."""
    calculated_planned_start: str | None = None
    calculated_planned_end: str | None = None
    planned_start: str | None = None
    planned_end: str | None = None
    completed_on_time: bool | None = None
    completed_at: str | None = None
    last_moved_at: str | None = None
    lane_changed_at: str | None = None
    column_changed_at: str | None = None
    first_moved_to_in_progress_at: str | None = None
    last_moved_to_done_at: str | None = None
    counters_recalculated_at: str | None = None
    sd_new_comment: bool = False
    email: str | None = None
    """Адрес для создания комментариев по email."""
    card_role: int | None = field(default=None, metadata={"data_key": "cardRole"})
    """Роль пользователя, сделавшего запрос: 1 = читатель, 2 = автор, 3 = админ."""


@dataclass(kw_only=True)
class CardCreate:
    title: str
    board_id: int
    column_id: int | None = None
    lane_id: int | None = None
    description: str | None = None
    owner_id: int | None = None
    owner_email: str | None = None
    responsible_id: int | None = None
    type_id: int | None = None
    service_id: int | None = None
    external_id: str | None = None
    asap: bool | None = None
    due_date: str | None = None
    due_date_time_present: bool | None = None
    expires_later: bool | None = None
    sort_order: float | None = None
    size_text: str | None = None
    position: int | None = None
    """1 = в начало, 2 = в конец. Переопределяет sort_order."""
    text_format_type_id: int | None = None
    """1 = markdown, 2 = html, 3 = jira wiki."""
    properties: dict[str, Any] | None = None


@dataclass(kw_only=True)
class CardUpdate:
    title: str | None = None
    description: str | None = None
    board_id: int | None = None
    column_id: int | None = None
    lane_id: int | None = None
    owner_id: int | None = None
    owner_email: str | None = None
    responsible_id: int | None = None
    type_id: int | None = None
    service_id: int | None = None
    external_id: str | None = None
    asap: bool | None = None
    due_date: str | None = None
    due_date_time_present: bool | None = None
    sort_order: float | None = None
    size_text: str | None = None
    blocked: bool | None = None
    """False — снимает все блокировки."""
    condition: int | None = None
    """1 = активна, 2 = в архиве, 3 = удалена."""
    archived: bool | None = None
    text_format_type_id: int | None = None
    sd_new_comment: bool | None = None
    prev_card_id: int | None = None
    """ID карточки, после которой нужно разместить текущую."""
    estimate_workload: float | None = None
    properties: dict[str, Any] | None = None


@dataclass(kw_only=True)
class CardLocationHistoryEntry:
    id: int
    card_id: int
    board_id: int
    column_id: int
    subcolumn_id: int | None = None
    lane_id: int
    sprint_id: int | None = None
    author_id: int
    author: dict[str, Any] | None = None
    condition: int
    """1 = активна, 2 = в архиве, 3 = удалена."""
    changed: str


@dataclass(kw_only=True)
class CardBaseline:
    id: int
    project_id: str
    baseline_id: str
    planned_start: str | None = None
    planned_end: str | None = None


@dataclass(kw_only=True)
class CardBatchUpdateFilter:
    board_id: int | None = None
    column_id: int | None = None
    lane_id: int | None = None
    owner_id: int | None = None
    type_id: int | None = None
    condition: int | None = None
    """1 = активна, 2 = в архиве."""


@dataclass(kw_only=True)
class CardBatchUpdate:
    attributes: dict[str, Any]
    order_by: dict[str, Any] | None = None
    board_id: int | None = None
    column_id: int | None = None
    lane_id: int | None = None
    owner_id: int | None = None
    type_id: int | None = None
    condition: int | None = None


@dataclass(kw_only=True)
class CardBatchUpdateJob:
    id: str
    """UUID фоновой задачи batch-update."""
