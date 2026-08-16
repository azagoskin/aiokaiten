from __future__ import annotations

from .base import KaitenModel


class CardServiceDeskRecipient(KaitenModel):
    card_id: int
    email: str
    user_id: int | None = None
    unsubscribed: bool = False
    """Флаг отписки от уведомлений service desk."""
    updater_id: int | None = None
    company_id: int | None = None
    created: str | None = None
    updated: str | None = None
