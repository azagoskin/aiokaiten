from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class Document:
    uid: str
    id: str
    """Дублирует ``uid`` (рабочий сервер отдаёт тот же UUID в
    обоих полях — см. README.md, раздел о расхождениях со
    спецификацией: там ``id`` документирован как ``integer``)."""
    title: str
    created: str | None = None
    updated: str | None = None
    archived: bool = False
    company_id: int | None = None
    author_id: int | None = None
    parent_entity_uid: str | None = None
    group_id: str | None = None
    """Устаревший алиас parent_entity_uid."""
    entity_type: str | None = None
    sort_order: float | None = None
    access: str | None = None
    """for_everyone = доступен всем, by_invite = по приглашению."""
    for_everyone_access_role_id: str | None = None
    data: str | None = None
    """Содержимое документа — сериализованный JSON в формате
    ProseMirror (строка, а не объект: рабочий сервер отдаёт
    его прямо так — см. README.md, раздел о расхождениях со
    спецификацией)."""
    version: int | None = None
    published_version: int | None = None
    publish_date: str | None = None
    public: bool = False
    hidden_on_public_site: bool = False
    settings: dict[str, Any] | None = None
    key: str | None = None
    redirect_url: str | None = None
    icon_type: str | None = None
    """emoji или material_icon."""
    icon_value: str | None = None
    icon_color: int | None = None
    path: str | None = None
    schema_version: int | None = None
    notification_period_start: str | None = None
    notification_period_end: str | None = None
    access_record: dict[str, Any] | None = None


@dataclass(kw_only=True)
class DocumentCreate:
    sort_order: float
    title: str | None = None
    parent_entity_uid: str | None = None
    for_everyone_access_role_id: str | None = None
    clone_uid: str | None = None
    clone_version: int | None = None
    key: str | None = None


@dataclass(kw_only=True)
class DocumentUpdate:
    title: str | None = None
    sort_order: float | None = None
    publish_date: str | None = None
    data: dict[str, Any] | None = None
    access: str | None = None
    """for_everyone = доступен всем, by_invite = по приглашению."""
    parent_entity_uid: str | None = None
    for_everyone_access_role_id: str | None = None
    public: bool | None = None
    redirect_url: str | None = None
    hidden_on_public_site: bool | None = None
    settings: dict[str, Any] | None = None
    backup_version: int | None = None
    published_version: int | str | None = None
    """Номер версии для публикации либо "current" для текущей."""
    key: str | None = None
    icon_type: str | None = None
    """emoji или material_icon."""
    icon_value: str | None = None
    icon_color: int | None = None
    """От 1 до 17."""
    notification_period_start: str | None = None
    notification_period_end: str | None = None
    slug: str | None = None
