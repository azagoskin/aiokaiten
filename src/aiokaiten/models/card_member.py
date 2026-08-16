from __future__ import annotations

from dataclasses import dataclass


@dataclass(kw_only=True)
class CardMember:
    id: int | None = None
    full_name: str | None = None
    email: str | None = None
    username: str | None = None
    avatar_initials_url: str | None = None
    avatar_uploaded_url: str | None = None
    initials: str | None = None
    avatar_type: int | None = None
    """1 = gravatar, 2 = инициалы, 3 = загруженный."""
    lng: str | None = None
    timezone: str | None = None
    theme: str | None = None
    activated: bool | None = None
    ui_version: int | None = None
    """1 = старый интерфейс, 2 = новый."""
    virtual: bool | None = None
    card_id: int | None = None
    user_id: int | None = None
    type: int | None = None
    """1 = участник, 2 = ответственный."""
    created: str | None = None
    updated: str | None = None
