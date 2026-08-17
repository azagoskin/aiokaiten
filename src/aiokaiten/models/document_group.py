from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class DocumentGroup:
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
    parent_group_id: str | None = None
    """Устаревший алиас parent_entity_uid."""
    entity_type: str | None = None
    sort_order: float | None = None
    access: str | None = None
    """for_everyone = доступна всем, by_invite = по приглашению."""
    for_everyone_access_role_id: str | None = None
    hostname: str | None = None
    redirect_url: str | None = None
    key: str | None = None
    icon_type: str | None = None
    """emoji или material_icon."""
    icon_value: str | None = None
    icon_color: int | None = None
    public: bool = False
    news_feed: bool = False
    hidden_on_public_site: bool = False
    path: str | None = None
    index_document_uid: str | None = None
    documents: list[dict[str, Any]] | None = None
    """Дочерние документы, присутствует не во всех ответах."""
    groups: list[dict[str, Any]] | None = None
    """Дочерние группы, присутствует не во всех ответах."""
    parent: dict[str, Any] | None = None
    author: dict[str, Any] | None = None
    access_record: dict[str, Any] | None = None


@dataclass(kw_only=True)
class DocumentGroupCreate:
    title: str
    parent_entity_uid: str | None = None
    for_everyone_access_role_id: str | None = None
    sort_order: float | None = None
    key: str | None = None


@dataclass(kw_only=True)
class DocumentGroupUpdate:
    title: str | None = None
    parent_entity_uid: str | None = None
    sort_order: float | None = None
    access: str | None = None
    """for_everyone = доступна всем, by_invite = по приглашению."""
    for_everyone_access_role_id: str | None = None
    hostname: str | None = None
    redirect_url: str | None = None
    key: str | None = None
    icon_type: str | None = None
    """emoji или material_icon."""
    icon_value: str | None = None
    icon_color: int | None = None
    hidden_on_public_site: bool | None = None
    news_feed: bool | None = None
    """Требует заданного hostname."""
    index_document_uid: str | None = None
