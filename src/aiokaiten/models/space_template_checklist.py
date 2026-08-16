from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class SpaceTemplateChecklistItem:
    uid: str
    text: str
    sort_order: float | None = None
    user_id: int | None = None
    """ID автора."""
    created: str | None = None
    updated: str | None = None


@dataclass(kw_only=True)
class SpaceTemplateChecklistItemCreate:
    text: str
    sort_order: float | None = None


@dataclass(kw_only=True)
class SpaceTemplateChecklistItemUpdate:
    text: str | None = None
    sort_order: float | None = None


@dataclass(kw_only=True)
class SpaceTemplateChecklist:
    uid: str
    name: str
    sort_order: float | None = None
    space_uid: str | None = None
    created: str | None = None
    updated: str | None = None
    items: list[SpaceTemplateChecklistItem] = field(default_factory=list)


@dataclass(kw_only=True)
class SpaceTemplateChecklistCreate:
    name: str
    sort_order: float | None = None


@dataclass(kw_only=True)
class SpaceTemplateChecklistUpdate:
    name: str | None = None
    sort_order: float | None = None
    space_uid: str | None = None
