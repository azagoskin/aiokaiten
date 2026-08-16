from __future__ import annotations

from typing import Any

from .base import KaitenModel


class Automation(KaitenModel):
    id: str
    name: str | None = None
    type: str | None = None
    """on_action (по событию) | on_date (по сроку) | on_demand (по кнопке)."""
    status: str | None = None
    """active | disabled | removed | broken."""
    trigger: dict[str, Any] | None = None
    actions: list[dict[str, Any]] = []
    conditions: dict[str, Any] | None = None
    space_uid: str | None = None
    company_id: int | None = None
    updater_id: int | None = None
    sort_order: float | None = None
    created: str | None = None
    updated: str | None = None


class AutomationCreate(KaitenModel):
    name: str
    type: str
    """on_action | on_date | on_demand."""
    trigger: dict[str, Any]
    """Условие срабатывания: {"type": ..., "hasToFireOnCardCreation": ..., "data": {...}}."""
    actions: list[dict[str, Any]]
    """Список выполняемых действий: [{"type": ..., "data": {...}}, ...]."""
    conditions: dict[str, Any] | None = None
    """Доп. фильтр: {"clause": "and"|"or", "conditions": [...]}."""


class AutomationUpdate(KaitenModel):
    name: str | None = None
    trigger: dict[str, Any] | None = None
    actions: list[dict[str, Any]] | None = None
    conditions: dict[str, Any] | None = None
    sort_order: float | None = None
