from __future__ import annotations

from urllib.parse import quote

from ..models.card_service_desk_recipient import CardServiceDeskRecipient
from .base import BaseResource


class CardServiceDeskRecipientsResource(BaseResource):
    async def add(self, card_id: int, *, email: str) -> CardServiceDeskRecipient:
        payload = await self._post(
            f"/cards/{card_id}/sd-external-recipients", json={"email": email}
        )
        return CardServiceDeskRecipient.model_validate(payload)

    async def remove(self, card_id: int, email: str) -> CardServiceDeskRecipient:
        payload = await self._delete(
            f"/cards/{card_id}/sd-external-recipients/{quote(email, safe='')}"
        )
        return CardServiceDeskRecipient.model_validate(payload)
