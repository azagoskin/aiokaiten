from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(kw_only=True)
class SpaceUserMembership:
    """Участник пространства (эндпоинты space-users, CRUD членства)."""

    id: int
    full_name: str | None = None
    email: str | None = None
    username: str | None = None
    avatar_initials_url: str | None = None
    avatar_uploaded_url: str | None = None
    initials: str | None = None
    avatar_type: int | None = None
    """1 = gravatar, 2 = initials, 3 = uploaded."""
    lng: str | None = None
    timezone: str | None = None
    theme: str | None = None
    created: str | None = None
    updated: str | None = None
    activated: bool = True
    ui_version: int | None = None
    """1 = старый интерфейс, 2 = новый."""
    virtual: bool = False
    apps_permissions: int | None = None
    """Уровень доступа: 0-6. Спецификация документирует поле
    как строку, но рабочий сервер отдаёт число — см. README.md,
    раздел о расхождениях со спецификацией."""
    temporarily_inactive: bool = False
    access_mod: str | None = None
    own_access_mod: str | None = None
    own_role_ids: list[str] = field(default_factory=list)
    current: bool = False
    entity_uid: str | None = None
    user_id: int | None = None


@dataclass(kw_only=True)
class SpaceUserInvite:
    email: str
    role_id: str | None = None
    """Пресеты: reader = '06ccb31f-426b-4fa3-b7e5-861daee95696',
    writer = 'a431ed00-1b32-4cc7-92b6-85e4bc7de40e',
    admin = '07ea3efc-a004-4d31-8683-4bb2084e209b'."""
    guest: bool | None = None
    operator_comment: str | None = None
    send_email: bool | None = None


@dataclass(kw_only=True)
class SpaceUserInviteResult:
    user: dict[str, Any]
    access_record: dict[str, Any]
    message: str | None = None


@dataclass(kw_only=True)
class SpaceUserRoleUpdate:
    role_id: str | None = None
    notifications_enabled: bool | None = None
    space_group_id: float | None = None
    settings: dict[str, Any] | None = None


@dataclass(kw_only=True)
class SpaceUserAccessRecord:
    id: int | None = None
    user_id: int | None = None
    entity_uid: str | None = None
    access_mod: str | None = None
    own_access_mod: str | None = None
    own_role_ids: list[str] | None = None
