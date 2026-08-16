from __future__ import annotations

from typing import Any

from .base import KaitenModel


class CardComment(KaitenModel):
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
    attachments: list[dict[str, Any]] = []
    email_addresses_to: str | None = None
    sd_external_recipients_cc: str | None = None
    sd_description: bool = False
    notification_sent: str | None = None


class CardCommentCreate(KaitenModel):
    text: str


class CardCommentUpdate(KaitenModel):
    text: str | None = None
