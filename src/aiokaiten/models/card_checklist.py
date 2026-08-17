from __future__ import annotations

from dataclasses import dataclass


@dataclass(kw_only=True)
class CardChecklistItem:
    id: int
    text: str
    sort_order: float | None = None
    checked: bool = False
    checker_id: int | None = None
    """ID пользователя, отметившего пункт выполненным."""
    user_id: int | None = None
    checked_at: str | None = None
    responsible_id: int | None = None
    deleted: bool = False
    due_date: str | None = None
    created: str | None = None
    updated: str | None = None


@dataclass(kw_only=True)
class CardChecklist:
    id: int
    uid: str | None = None
    name: str
    policy_id: int | None = None
    """Ссылка на чек-лист-шаблон, если чек-лист создан из шаблона."""
    checklist_id: int | None = None
    sort_order: float | None = None
    deleted: bool = False
    items: list[CardChecklistItem] | None = None
    created: str | None = None
    updated: str | None = None
    fts_version: int | None = None
    """Версия полнотекстового поиска. Спецификация документирует
    поле как строку, но рабочий сервер отдаёт число — см.
    README.md, раздел о расхождениях со спецификацией."""


@dataclass(kw_only=True)
class CardChecklistCreate:
    name: str
    sort_order: float | None = None
    items_source_checklist_id: int | None = None
    """ID чек-листа, из которого нужно скопировать пункты."""
    exclude_item_ids: list[int] | None = None
    source_share_id: int | None = None


@dataclass(kw_only=True)
class CardChecklistUpdate:
    name: str | None = None
    sort_order: float | None = None
    card_id: int | None = None
    """Переносит чек-лист на другую карточку."""


@dataclass(kw_only=True)
class CardChecklistItemCreate:
    text: str
    sort_order: float | None = None
    checked: bool | None = None
    due_date: str | None = None
    responsible_id: int | None = None


@dataclass(kw_only=True)
class CardChecklistItemUpdate:
    text: str | None = None
    sort_order: float | None = None
    checklist_id: int | None = None
    checked: bool | None = None
    due_date: str | None = None
    responsible_id: int | None = None
