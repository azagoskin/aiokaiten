from __future__ import annotations

from typing import Any

from .base import KaitenModel


class CustomProperty(KaitenModel):
    id: int
    uid: str | None = None
    name: str
    type: str
    """string, number, date, email, phone, checkbox, select, formula, url, collective_score,
    vote, collective_vote, catalog, user, attachment."""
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


class CustomPropertyCreate(KaitenModel):
    name: str
    type: str
    """string, number, date, email, phone, checkbox, select, formula, url, collective_score,
    vote, collective_vote, catalog, user, attachment."""
    show_on_facade: bool | None = None
    multiline: bool | None = None
    vote_variant: str | None = None
    """rating, scale, emoji_set — только для типов vote/collective_vote."""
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


class CustomPropertyUpdate(KaitenModel):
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


class CustomPropertyRef(KaitenModel):
    """Короткий ответ на операции с деревом свойств — содержит только id свойства."""

    id: int


class CustomPropertyTreeEntity(KaitenModel):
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


class CustomPropertyTreeEntityCreate(KaitenModel):
    tree_entity_uid: str


class CustomPropertySelectValue(KaitenModel):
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


class CustomPropertySelectValueCreate(KaitenModel):
    value: str
    color: int | None = None


class CustomPropertySelectValueUpdate(KaitenModel):
    value: str | None = None
    color: int | None = None
    condition: str | None = None
    """active, inactive."""
    sort_order: float | None = None
    deleted: bool | None = None


class CustomPropertyCatalogValue(KaitenModel):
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


class CustomPropertyCatalogValueCreate(KaitenModel):
    value: dict[str, Any]
    """Пары key: value, где key — uid поля каталога, value — значение этого поля."""


class CustomPropertyCatalogValueUpdate(KaitenModel):
    condition: str | None = None
    """active, inactive."""
    value: dict[str, Any] | None = None
    deleted: bool | None = None


class CustomPropertyCollectiveScoreValue(KaitenModel):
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


class CustomPropertyCollectiveScoreValueCreate(KaitenModel):
    value: str


class CustomPropertyCollectiveScoreValueUpdate(KaitenModel):
    value: str | None = None


class CustomPropertyCollectiveVoteValue(KaitenModel):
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


class CustomPropertyCollectiveVoteValueCreate(KaitenModel):
    emoji_vote: str | None = None
    number_vote: int | None = None


class CustomPropertyCollectiveVoteValueUpdate(KaitenModel):
    number_vote: int | None = None
