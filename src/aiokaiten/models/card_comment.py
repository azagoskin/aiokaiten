from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(kw_only=True)
class CardComment:
    id: int
    uid: str | None = None
    text: str
    type: int | None = None
    """1 = markdown, 2 = html."""
    card_id: int
    author_id: int | None = None
    author: dict[str, Any] | None = None
    created: str | None = None
    updated: str | None = None
    edited: bool = False
    internal: bool = False
    deleted: bool = False
    attachments: list[dict[str, Any]] = field(default_factory=list)
    attacments: list[dict[str, Any]] = field(default_factory=list)
    """Дублирует ``attachments`` — так поле называется в API
    (опечатка в самом Kaiten)."""
    email_addresses_to: str | None = None
    sd_external_recipients_cc: str | None = None
    sd_description: bool = False
    notification_sent: str | None = None


@dataclass(kw_only=True)
class CardCommentCreate:
    text: str


@dataclass(kw_only=True)
class CardCommentUpdate:
    text: str | None = None
