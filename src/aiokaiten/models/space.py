from __future__ import annotations

from typing import Any

from .base import KaitenModel


class Space(KaitenModel):
    id: int
    uid: str | None = None
    title: str
    created: str | None = None
    updated: str | None = None
    archived: bool = False
    access: str | None = None
    entity_type: str | None = None
    path: str | None = None
    sort_order: float | None = None
    parent_entity_uid: str | None = None
    company_id: int | None = None
    external_id: str | None = None
    settings: dict[str, Any] | None = None


class SpaceCreate(KaitenModel):
    title: str
    parent_entity_uid: str | None = None
    external_id: str | None = None


class SpaceUpdate(KaitenModel):
    title: str | None = None
    archived: bool | None = None
    external_id: str | None = None
