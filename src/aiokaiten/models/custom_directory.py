from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(kw_only=True)
class CustomDirectoryFieldSpec:
    """Описание поля в составе тела запроса создания/обновления
    справочника."""

    name: str
    type: str
    """string | number | date | email | url | phone | checkbox |
    select | user | catalog | directory_link | file."""
    required: bool | None = None


@dataclass(kw_only=True)
class CustomDirectoryField:
    id: str
    custom_directory_id: str | None = None
    name: str
    type: str | None = None
    """string | number | date | email | url | phone | checkbox |
    select | user | catalog | directory_link | file."""
    required: bool = False
    is_display: bool = False
    sort_order: int | None = None
    condition: str | None = None
    """active | inactive | removed."""
    custom_property_uid: str | None = None
    """Для полей select/user/catalog."""
    linked_directory_id: str | None = None
    """Для полей типа directory_link."""
    author: dict[str, Any] | None = None
    linkedDirectory: dict[str, Any] | None = None
    customProperty: dict[str, Any] | None = None
    created: str | None = None
    updated: str | None = None


@dataclass(kw_only=True)
class CustomDirectoryFieldCreate:
    name: str
    type: str
    """string | number | date | email | url | phone | checkbox |
    select | user | catalog | directory_link | file."""
    sort_order: int | None = None
    required: bool | None = None
    is_display: bool | None = None


@dataclass(kw_only=True)
class CustomDirectoryFieldUpdate:
    name: str | None = None
    condition: str | None = None
    """active | inactive | removed."""
    sort_order: int | None = None
    required: bool | None = None
    is_display: bool | None = None


@dataclass(kw_only=True)
class CustomDirectory:
    id: str
    name: str
    description: str | None = None
    condition: str | None = None
    """active | inactive | removed."""
    settings: dict[str, Any] | None = None
    author_uid: str | None = None
    company_uid: str | None = None
    records_count: int | None = None
    """Присутствует только при include_records_count=true."""
    created: str | None = None
    updated: str | None = None
    fields: list[CustomDirectoryField] = field(default_factory=list)
    author: dict[str, Any] | None = None


@dataclass(kw_only=True)
class CustomDirectoryCreate:
    name: str
    description: str | None = None
    multi_select: bool | None = None
    allow_editing: bool | None = None
    display_field_index: int | None = None
    fields: list[CustomDirectoryFieldSpec] | None = None


@dataclass(kw_only=True)
class CustomDirectoryUpdate:
    name: str | None = None
    description: str | None = None
    condition: str | None = None
    """active | inactive | removed."""
    multi_select: bool | None = None
    allow_editing: bool | None = None
    fields: list[CustomDirectoryFieldSpec] | None = None
    """Полный список полей — поля, отсутствующие в списке, будут
    мягко удалены."""


@dataclass(kw_only=True)
class CustomDirectoryRecord:
    id: str
    custom_directory_id: str | None = None
    display_value: str | None = None
    condition: str | None = None
    """active | inactive | removed."""
    author_uid: str | None = None
    updater_uid: str | None = None
    created: str | None = None
    updated: str | None = None
    author: dict[str, Any] | None = None
    updater: dict[str, Any] | None = None
    values: list[dict[str, Any]] = field(default_factory=list)


@dataclass(kw_only=True)
class CustomDirectoryRecordCreate:
    values: dict[str, Any]
    """Ключи — ID полей справочника; значения — объект
    (одиночный выбор) или список объектов (multi_select)."""


@dataclass(kw_only=True)
class CustomDirectoryRecordUpdate:
    condition: str | None = None
    """active | inactive | removed."""
    values: dict[str, Any] | None = None


@dataclass(kw_only=True)
class CustomDirectoryRecordCard:
    id: int
    uid: str | None = None
    title: str
