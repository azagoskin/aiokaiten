from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(kw_only=True)
class Group:
    id: int
    uid: str
    name: str
    permissions: int | None = None
    """Битовая маска прав доступа группы."""
    add_to_cards_and_spaces_enabled: bool | None = None
    """Разрешает добавлять всех пользователей группы на карточки
    в её пространствах."""
    created: str | None = None
    updated: str | None = None


@dataclass(kw_only=True)
class GroupCreate:
    name: str
    permissions: int | None = None
    add_to_cards_and_spaces_enabled: bool | None = None


@dataclass(kw_only=True)
class GroupUpdate:
    name: str | None = None
    permissions: int | None = None
    add_to_cards_and_spaces_enabled: bool | None = None


@dataclass(kw_only=True)
class GroupEntity:
    group_id: int
    entity_uid: str
    access_mod: str | None = None
    """Модификатор доступа с учётом наследуемых модификаторов."""
    own_access_mod: str | None = None
    """Собственный модификатор доступа сущности."""
    role_ids: list[str] = field(default_factory=list)
    """Роли сущности с учётом унаследованных."""
    own_role_ids: list[str] = field(default_factory=list)
    role_permissions: dict[str, Any] | None = None


@dataclass(kw_only=True)
class GroupEntityListItem:
    uid: str
    path: str | None = None
    """Внутренний путь до сущности."""
    title: str | None = None
    own_role_ids: list[str] = field(default_factory=list)
    entity_type: str | None = None
    """space, document, document_group, story_map."""


@dataclass(kw_only=True)
class GroupEntityCreate:
    entity_uid: str
    role_ids: list[str]


@dataclass(kw_only=True)
class GroupEntityUpdate:
    role_ids: list[str]
