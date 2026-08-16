from __future__ import annotations

from .base import KaitenModel


class CardExternalLink(KaitenModel):
    id: int
    card_id: int | None = None
    url: str
    description: str | None = None
    external_link_id: int | None = None
    created: str | None = None
    updated: str | None = None


class CardExternalLinkCreate(KaitenModel):
    url: str
    description: str | None = None


class CardExternalLinkUpdate(KaitenModel):
    url: str | None = None
    description: str | None = None
