from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(kw_only=True)
class CompanyUser:
    id: int
    uid: str | None = None
    username: str | None = None
    full_name: str | None = None
    email: str | None = None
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
    email_blocked: str | None = None
    email_blocked_reason: str | None = None
    delete_requested_at: str | None = None
    permissions: int | None = None
    """Права компании (с учётом унаследованных прав групп)."""
    own_permissions: int | None = None
    user_id: int | None = None
    company_id: int | None = None
    default_space_id: int | None = None
    role: int | None = None
    """1 = владелец, 2 = пользователь, 3 = деактивирован."""
    email_frequency: int | None = None
    """1 = никогда, 2 = мгновенно."""
    email_settings: dict[str, Any] | None = None
    slack_id: int | None = None
    slack_settings: dict[str, Any] | None = None
    notification_settings: dict[str, Any] | None = None
    notification_enabled_channels: list[Any] = field(default_factory=list)
    slack_private_channel_id: int | None = None
    telegram_sd_bot_enabled: bool = False
    apps_permissions: str | None = None
    """Уровень доступа: 0-6."""
    invite_last_sent_at: str | None = None
    external: bool = False
    last_request_date: str | None = None
    last_request_method: str | None = None
    work_time_settings: dict[str, Any] | None = None
    personal_settings: dict[str, Any] | None = None
    locked: bool = False
    take_licence: bool = False
    temporarily_inactive: bool = False
    spaces: list[dict[str, Any]] = field(default_factory=list)
    groups: dict[str, Any] | None = None


@dataclass(kw_only=True)
class CompanyUserUpdate:
    apps_permissions: int | None = None
    """Уровень доступа: 0=нет, 1=полный Kaiten, 2=гость Kaiten,
    4=только сервис-деск, 5=полный Kaiten+сервис-деск,
    6=гость Kaiten+сервис-деск."""
    temporarily_inactive: bool | None = None
