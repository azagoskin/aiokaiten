from __future__ import annotations

from .base import KaitenModel


class UserRole(KaitenModel):
    id: int
    uid: str | None = None
    name: str
    company_id: int | None = None
    created: str | None = None
    updated: str | None = None


class UserRoleCreate(KaitenModel):
    name: str


class UserRoleUpdate(KaitenModel):
    name: str
