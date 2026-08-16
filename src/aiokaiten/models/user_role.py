from __future__ import annotations

from dataclasses import dataclass


@dataclass(kw_only=True)
class UserRole:
    id: int
    uid: str | None = None
    name: str
    company_id: int | None = None
    created: str | None = None
    updated: str | None = None


@dataclass(kw_only=True)
class UserRoleCreate:
    name: str


@dataclass(kw_only=True)
class UserRoleUpdate:
    name: str
