from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(kw_only=True)
class User:
    id: int
    uid: str | None = None
    user_uid: str | None = None
    """Дублирует uid."""
    user_id: int | None = None
    full_name: str | None = None
    email: str | None = None
    username: str | None = None
    initials: str | None = None
    avatar_initials_url: str | None = None
    avatar_uploaded_url: str | None = None
    avatar_type: int | None = None
    """1 = gravatar, 2 = initials, 3 = uploaded."""
    timezone: str | None = None
    theme: str | None = None
    lng: str | None = None
    """Язык интерфейса."""
    created: str | None = None
    updated: str | None = None
    activated: bool = True
    virtual: bool = False
    company_id: int | None = None
    default_space_id: int | None = None
    role: int | None = None
    """1 = владелец, 2 = пользователь, 3 = деактивирован."""
    external: bool = False
    ui_version: int | None = None
    """1 = старый интерфейс, 2 = новый."""
    permissions: int | None = None
    apps_permissions: int | None = None
    """Уровень доступа: 0-6. Спецификация документирует поле
    как строку, но рабочий сервер отдаёт число — см. README.md,
    раздел о расхождениях со спецификацией."""
    email_frequency: int | None = None
    """1 = никогда, 2 = мгновенно."""
    email_settings: dict[str, Any] | None = None
    slack_id: int | None = None
    slack_settings: dict[str, Any] | None = None
    slack_private_channel_id: int | None = None
    telegram_id: int | None = None
    telegram_settings: dict[str, Any] | None = None
    telegram_sd_bot_enabled: bool = False
    sd_telegram_id: int | None = None
    notification_settings: dict[str, Any] | None = None
    notification_enabled_channels: list[str] = field(default_factory=list)
    work_time_settings: dict[str, Any] | None = None
    news_subscription: bool = False
    has_password: bool = False
    invite_last_sent_at: str | None = None
    last_request_date: str | None = None
    last_request_method: str | None = None
    include_inactive: bool = False
    email_blocked: str | None = None
    email_blocked_reason: str | None = None
    delete_requested_at: str | None = None
    delete_confirmation_sent_at: str | None = None
    show_tour: bool = False
    chat_enabled: bool = False
    eula_accepted_at: str | None = None
    terms_of_service_accepted_at: str | None = None
    privacy_policy_accepted_at: str | None = None
    block_uid: str | None = None
    """UID блокировки (в контексте card-блокеров)."""


@dataclass(kw_only=True)
class UserUpdate:
    username: str | None = None
    full_name: str | None = None
    initials: str | None = None
    avatar_type: int | None = None
    """1 - gravatar, 2 - initials, 3 - uploaded."""
    password: str | None = None
    old_password: str | None = None
    lng: str | None = None
    default_space_id: int | None = None
    theme: str | None = None
    """light | dark | auto."""
    email_frequency: int | None = None
    """1 - never, 2 - instantly."""
    timezone: str | None = None
    subject_by: int | None = None
    """1 - id and title, 2 - action."""
    email_settings: dict[str, Any] | None = None
    telegram_settings: dict[str, Any] | None = None
    slack_settings: dict[str, Any] | None = None
    notification_enabled_channels: list[str] = field(default_factory=list)
    notification_settings: dict[str, Any] | None = None
    ui_version: int | None = None
    """1 - old ui, 2 - new ui."""


@dataclass(kw_only=True)
class SpaceUser:
    id: int
    """ID пользователя."""
    space_id: int | None = None
    full_name: str | None = None
    email: str | None = None
    role_id: int | None = None
    username: str | None = None
    initials: str | None = None
    avatar_initials_url: str | None = None
    avatar_uploaded_url: str | None = None
    avatar_type: int | None = None
    """1 = gravatar, 2 = initials, 3 = uploaded."""
    lng: str | None = None
    timezone: str | None = None
    theme: str | None = None
    """light | dark | auto."""
    created: str | None = None
    updated: str | None = None
    activated: bool = True
    virtual: bool = False
    temporarily_inactive: bool = False
    ui_version: int | None = None
    """1 = старый интерфейс, 2 = новый."""
    apps_permissions: int | None = None
    """Уровень доступа: 0-6. Спецификация документирует поле
    как строку, но рабочий сервер отдаёт число — см. README.md,
    раздел о расхождениях со спецификацией."""
    access_mod: str | None = None
    """Модификатор доступа с учётом наследования."""
    own_access_mod: str | None = None
    own_role_ids: list[str] = field(default_factory=list)
    current: bool = False
    """Флаг, что это пользователь, от чьего имени сделан запрос."""
