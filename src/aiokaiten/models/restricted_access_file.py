from __future__ import annotations

from .base import KaitenModel


class RestrictedAccessFile(KaitenModel):
    """Общие поля файла из API restricted-access-*-files.

    Доступны только при включённом "Restricted file access" в настройках компании.
    """

    id: str
    """UUID файла."""
    name: str
    size: str | None = None
    """Размер в байтах (bigint, приходит строкой)."""
    mime_type: str | None = None
    author_uid: str | None = None
    card_uid: str | None = None
    company_uid: str | None = None
    entity_type: str | None = None
    created: str | None = None
    updated: str | None = None
    card_cover: bool = False
    url: str | None = None
    """Временная подписанная ссылка на содержимое — только в ответе get-файла."""


class RestrictedAccessCardFile(RestrictedAccessFile):
    pass


class CommentFile(RestrictedAccessFile):
    comment_uid: str | None = None


class CustomPropertyFile(RestrictedAccessFile):
    custom_property_uid: str | None = None


class RestrictedAccessFileUpdate(KaitenModel):
    name: str | None = None
    card_cover: bool | None = None
    """Использовать изображение как обложку карточки."""
