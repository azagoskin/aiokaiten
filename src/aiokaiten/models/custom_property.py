from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class CustomProperty:
    id: int
    uid: str | None = None
    name: str
    type: str
    """string, number, date, email, phone, checkbox, select,
    formula, url, collective_score, vote, collective_vote,
    catalog, user, attachment."""
    show_on_facade: bool = False
    multiline: bool = False
    fields_settings: dict[str, Any] | None = None
    author_id: int | None = None
    company_id: int | None = None
    created: str | None = None
    updated: str | None = None
    condition: str | None = None
    """active, inactive."""
    colorful: bool = False
    multi_select: bool = False
    values_creatable_by_users: bool = False
    data: dict[str, Any] | None = None
    values_type: str | None = None
    """number, text — для типов collective_score/collective_vote."""
    vote_variant: str | None = None
    """rating, scale, emoji_set — для типов vote/collective_vote."""
    protected: bool = False
    color: int | None = None
    external_id: str | None = None


@dataclass(kw_only=True)
class CustomPropertyCreate:
    name: str
    type: str
    """string, number, date, email, phone, checkbox, select,
    formula, url, collective_score, vote, collective_vote,
    catalog, user, attachment."""
    show_on_facade: bool | None = None
    multiline: bool | None = None
    vote_variant: str | None = None
    """rating, scale, emoji_set — только для типов
    vote/collective_vote."""
    values_type: str | None = None
    """number, text — только для сборных типов значений."""
    colorful: bool | None = None
    multi_select: bool | None = None
    values_creatable_by_users: bool | None = None
    data: dict[str, Any] | None = None
    formula: str | None = None
    formula_source_card: dict[str, Any] | None = None
    color: int | None = None
    fields_settings: dict[str, Any] | None = None


@dataclass(kw_only=True)
class CustomPropertyUpdate:
    name: str | None = None
    show_on_facade: bool | None = None
    multiline: bool | None = None
    condition: str | None = None
    """active, inactive."""
    colorful: bool | None = None
    multi_select: bool | None = None
    values_creatable_by_users: bool | None = None
    data: dict[str, Any] | None = None
    color: int | None = None
    fields_settings: dict[str, Any] | None = None
    is_used_as_progress: bool | None = None


@dataclass(kw_only=True)
class CustomPropertyRef:
    """Короткий ответ на операции с деревом свойств — содержит
    только id свойства."""

    id: int


@dataclass(kw_only=True)
class CustomPropertyTreeEntity:
    uid: str
    title: str | None = None
    sort_order: float | None = None
    archived: bool = False
    access: str | None = None
    for_everyone_access_role_id: str | None = None
    entity_type: str | None = None
    path: str | None = None
    parent_entity_uid: str | None = None
    company_id: int | None = None
    protected: bool = False


@dataclass(kw_only=True)
class CustomPropertyTreeEntityCreate:
    tree_entity_uid: str


@dataclass(kw_only=True)
class CustomPropertySelectValue:
    id: int
    custom_property_id: int
    value: str
    color: int | None = None
    author_id: int | None = None
    company_id: int | None = None
    condition: str | None = None
    """active, inactive."""
    sort_order: float | None = None
    external_id: str | None = None
    created: str | None = None
    updated: str | None = None


@dataclass(kw_only=True)
class CustomPropertySelectValueCreate:
    value: str
    color: int | None = None


@dataclass(kw_only=True)
class CustomPropertySelectValueUpdate:
    value: str | None = None
    color: int | None = None
    condition: str | None = None
    """active, inactive."""
    sort_order: float | None = None
    deleted: bool | None = None


@dataclass(kw_only=True)
class CustomPropertyCatalogValue:
    id: int
    custom_property_id: int
    value: dict[str, Any]
    name: str | None = None
    condition: str | None = None
    """active, inactive."""
    created: str | None = None
    updated: str | None = None
    author_id: int | None = None
    updater_id: int | None = None


@dataclass(kw_only=True)
class CustomPropertyCatalogValueCreate:
    value: dict[str, Any]
    """Пары key: value, где key — uid поля каталога,
    value — значение этого поля."""


@dataclass(kw_only=True)
class CustomPropertyCatalogValueUpdate:
    condition: str | None = None
    """active, inactive."""
    value: dict[str, Any] | None = None
    deleted: bool | None = None


@dataclass(kw_only=True)
class CustomPropertyCollectiveScoreValue:
    id: int
    custom_property_id: int
    value: str | None = None
    card_id: int | None = None
    author_id: int | None = None
    updater_id: int | None = None
    company_id: int | None = None
    author: dict[str, Any] | None = None
    created: str | None = None
    updated: str | None = None


@dataclass(kw_only=True)
class CustomPropertyCollectiveScoreValueCreate:
    value: str


@dataclass(kw_only=True)
class CustomPropertyCollectiveScoreValueUpdate:
    value: str | None = None


@dataclass(kw_only=True)
class CustomPropertyCollectiveVoteValue:
    id: int
    custom_property_id: int
    number_vote: int | None = None
    """Значение для vote_variant rating/scale."""
    emoji_vote: str | None = None
    """Значение для vote_variant emoji_set."""
    card_id: int | None = None
    author_id: int | None = None
    company_id: int | None = None
    author: dict[str, Any] | None = None
    created: str | None = None
    updated: str | None = None


@dataclass(kw_only=True)
class CustomPropertyCollectiveVoteValueCreate:
    emoji_vote: str | None = None
    number_vote: int | None = None


@dataclass(kw_only=True)
class CustomPropertyCollectiveVoteValueUpdate:
    number_vote: int | None = None
