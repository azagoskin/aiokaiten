from __future__ import annotations

from typing import Any

from .base import KaitenModel


class Group(KaitenModel):
    id: int
    uid: str
    name: str
    permissions: int | None = None
    """Битовая маска прав доступа группы."""
    add_to_cards_and_spaces_enabled: bool | None = None
    """Разрешает добавлять всех пользователей группы на карточки в её пространствах."""
    created: str | None = None
    updated: str | None = None


class GroupCreate(KaitenModel):
    name: str
    permissions: int | None = None
    add_to_cards_and_spaces_enabled: bool | None = None


class GroupUpdate(KaitenModel):
    name: str | None = None
    permissions: int | None = None
    add_to_cards_and_spaces_enabled: bool | None = None


class GroupEntity(KaitenModel):
    group_id: int
    entity_uid: str
    access_mod: str | None = None
    """Модификатор доступа с учётом наследуемых модификаторов."""
    own_access_mod: str | None = None
    """Собственный модификатор доступа сущности."""
    role_ids: list[str] = []
    """Роли сущности с учётом унаследованных."""
    own_role_ids: list[str] = []
    role_permissions: dict[str, Any] | None = None


class GroupEntityListItem(KaitenModel):
    uid: str
    path: str | None = None
    """Внутренний путь до сущности."""
    title: str | None = None
    own_role_ids: list[str] = []
    entity_type: str | None = None
    """space, document, document_group, story_map."""


class GroupEntityCreate(KaitenModel):
    entity_uid: str
    role_ids: list[str]


class GroupEntityUpdate(KaitenModel):
    role_ids: list[str]
