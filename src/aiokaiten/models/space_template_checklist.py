from __future__ import annotations

from .base import KaitenModel


class SpaceTemplateChecklistItem(KaitenModel):
    uid: str
    text: str
    sort_order: float | None = None
    user_id: int | None = None
    """ID автора."""
    created: str | None = None
    updated: str | None = None


class SpaceTemplateChecklistItemCreate(KaitenModel):
    text: str
    sort_order: float | None = None


class SpaceTemplateChecklistItemUpdate(KaitenModel):
    text: str | None = None
    sort_order: float | None = None


class SpaceTemplateChecklist(KaitenModel):
    uid: str
    name: str
    sort_order: float | None = None
    space_uid: str | None = None
    created: str | None = None
    updated: str | None = None
    items: list[SpaceTemplateChecklistItem] = []


class SpaceTemplateChecklistCreate(KaitenModel):
    name: str
    sort_order: float | None = None


class SpaceTemplateChecklistUpdate(KaitenModel):
    name: str | None = None
    sort_order: float | None = None
    space_uid: str | None = None
