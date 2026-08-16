from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class TreeEntityRole:
    id: str
    name: str
    sort_order: float | None = None
    new_permissions_default_value: bool | None = None
    """Выдавать ли новые права по умолчанию."""
    role_permissions: dict[str, Any] | None = None
    created: str | None = None
    updated: str | None = None


@dataclass(kw_only=True)
class TreeEntity:
    uid: str
    title: str | None = None
    sort_order: float | None = None
    archived: bool = False
    access: str | None = None
    for_everyone_access_role_id: str | None = None
    entity_type: str | None = None
    path: str | None = None
    """Внутренний путь до сущности."""
    parent_entity_uid: str | None = None
    company_id: int | None = None
    protected: bool = False
    """Управляет видимостью в сайдбаре."""
