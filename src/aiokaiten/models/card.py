from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(kw_only=True)
class Card:
    id: int
    title: str
    description: str | None = None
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
    sort_order: float | None = None
    due_date: str | None = None
    due_date_time_present: bool = False
    created: str | None = None
    updated: str | None = None
    version: int | None = None
    updater_id: int | None = None
    size: float | None = None
    size_unit: str | None = None
    size_text: str | None = None
    external_id: str | None = None
    service_id: int | None = None
    sprint_id: int | None = None
    milestone_id: int | None = None
    tag_ids: list[int] = field(default_factory=list)
    blocking_card: bool = False
    blocked: bool = False
    parents_count: int = 0
    children_count: int = 0
    children_done: int = 0
    comments_total: int = 0
    comment_last_added_at: str | None = None
    public: bool = False
    share_id: str | None = None
    source: str | None = None
    """Источник: app, api, email, telegram, slack, webhook, import, schedule, automation."""
    properties: dict[str, Any] | None = None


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
