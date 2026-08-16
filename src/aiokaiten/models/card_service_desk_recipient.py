from __future__ import annotations

from dataclasses import dataclass


@dataclass(kw_only=True)
class CardServiceDeskRecipient:
    card_id: int
    email: str
    user_id: int | None = None
    unsubscribed: bool = False
    """Флаг отписки от уведомлений service desk."""
    updater_id: int | None = None
    company_id: int | None = None
    created: str | None = None
    updated: str | None = None
