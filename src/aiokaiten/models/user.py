from __future__ import annotations

from dataclasses import dataclass


@dataclass(kw_only=True)
class User:
    id: int
    full_name: str | None = None
    email: str | None = None
    username: str | None = None
    initials: str | None = None
    avatar_initials_url: str | None = None
    avatar_uploaded_url: str | None = None
    timezone: str | None = None
    theme: str | None = None
    created: str | None = None
    updated: str | None = None
    activated: bool = True
    company_id: int | None = None
    default_space_id: int | None = None
    role: int | None = None
    """1 = владелец, 2 = пользователь, 3 = деактивирован."""
    external: bool = False


@dataclass(kw_only=True)
class SpaceUser:
    id: int
    """ID пользователя."""
    space_id: int | None = None
    full_name: str | None = None
    email: str | None = None
    role_id: int | None = None
