from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(kw_only=True)
class Space:
    id: int
    uid: str | None = None
    entity_uid: str | None = None
    title: str
    created: str | None = None
    updated: str | None = None
    archived: bool = False
    access: str | None = None
    access_mod: str | None = None
    """Модификатор доступа с учётом наследования."""
    entity_type: str | None = None
    path: str | None = None
    sort_order: float | None = None
    parent_entity_uid: str | None = None
    company_id: int | None = None
    external_id: str | None = None
    settings: dict[str, Any] | None = None
    for_everyone_access_role_id: str | None = None
    allowed_card_type_ids: list[int] = field(default_factory=list)
    hidden_card_type_uids: list[str] = field(default_factory=list)
    users: list[dict[str, Any]] = field(default_factory=list)
    boards: list[dict[str, Any]] = field(default_factory=list)
    user_id: int | None = None
    """ID пользователя из запроса (например, при получении своих прав на пространство)."""


@dataclass(kw_only=True)
class SpaceCreate:
    title: str
    parent_entity_uid: str | None = None
    external_id: str | None = None


@dataclass(kw_only=True)
class SpaceUpdate:
    title: str | None = None
    archived: bool | None = None
    external_id: str | None = None
