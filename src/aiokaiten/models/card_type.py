from __future__ import annotations

from typing import Any

from .base import KaitenModel


class CardType(KaitenModel):
    id: int
    company_id: int | None = None
    letter: str
    name: str
    color: int | None = None
    description_template: str | None = None
    archived: bool = False
    properties: dict[str, Any] | None = None
    """Устарело, будет удалено после 31.01.2026 — использовать ``card_properties``."""
    card_properties: list[dict[str, Any]] = []
    suggest_fields: bool = False
    created: str | None = None
    updated: str | None = None


class CardTypeCreate(KaitenModel):
    letter: str
    """1 символ, либо до 11 символов для эмодзи."""
    name: str
    color: int
    """Числовой идентификатор цвета, от 2 до 25."""
    card_properties: list[dict[str, Any]] | None = None
    suggest_fields: bool | None = None


class CardTypeUpdate(KaitenModel):
    letter: str | None = None
    name: str | None = None
    color: int | None = None
    card_properties: list[dict[str, Any]] | None = None
    suggest_fields: bool | None = None
