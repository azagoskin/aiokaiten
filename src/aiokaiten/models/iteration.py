from __future__ import annotations

from typing import Any

from .base import KaitenModel


class Iteration(KaitenModel):
    id: str
    """UUID итерации."""
    space_uid: str
    title: str
    goal: str | None = None
    status: str | None = None
    """planned, active, closed или removed."""
    creator_uid: str | None = None
    updater_uid: str | None = None
    start_date: str | None = None
    finish_date: str | None = None
    actual_finish_date: str | None = None
    sort_order: float | None = None
    data: dict[str, Any] | None = None
    """Закэшированная статистика (committed/velocity/doneCount/totalCount)."""
    moved_cards: list[dict[str, Any]] | None = None
    """Заполняется при закрытии/удалении с переносом карточек в new_iteration_id."""
    created: str | None = None
    updated: str | None = None
    cards: list[dict[str, Any]] | None = None
    """Присутствует при запросе списка с with_data=cards."""


class IterationCreate(KaitenModel):
    title: str
    goal: str | None = None
    start_date: str | None = None
    finish_date: str | None = None


class IterationUpdate(KaitenModel):
    title: str | None = None
    goal: str | None = None
    status: str | None = None
    """planned, active или closed. Разрешены переходы planned→active и active→closed."""
    start_date: str | None = None
    finish_date: str | None = None
    actual_finish_date: str | None = None
    new_iteration_id: str | None = None
    """Куда перенести незавершённые карточки при закрытии итерации."""


class IterationCard(KaitenModel):
    iteration_id: str
    card_uid: str
    added_by_uid: str | None = None
    removed_at: str | None = None
    removed_by_uid: str | None = None
    sort_order: float | None = None
    created: str | None = None
    updated: str | None = None
