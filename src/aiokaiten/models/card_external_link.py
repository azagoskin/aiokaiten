from __future__ import annotations

from dataclasses import dataclass


@dataclass(kw_only=True)
class CardExternalLink:
    id: int
    card_id: int | None = None
    url: str
    description: str | None = None
    external_link_id: int | None = None
    created: str | None = None
    updated: str | None = None


@dataclass(kw_only=True)
class CardExternalLinkCreate:
    url: str
    description: str | None = None


@dataclass(kw_only=True)
class CardExternalLinkUpdate:
    url: str | None = None
    description: str | None = None
