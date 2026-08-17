from __future__ import annotations

from ..models.card_external_link import (
    CardExternalLink,
    CardExternalLinkCreate,
    CardExternalLinkUpdate,
)
from .base import BaseResource


class CardExternalLinksResource(BaseResource):
    async def add(
        self, card_id: int, data: CardExternalLinkCreate
    ) -> CardExternalLink:
        payload = await self._post(
            f"/cards/{card_id}/external-links", json=self._dump(data)
        )
        return self._load(CardExternalLink, payload)

    async def list(self, card_id: int) -> list[CardExternalLink]:
        data = await self._get(f"/cards/{card_id}/external-links")
        return self._load_list(CardExternalLink, data)

    async def update(
        self, card_id: int, link_id: int, data: CardExternalLinkUpdate
    ) -> CardExternalLink:
        payload = await self._patch(
            f"/cards/{card_id}/external-links/{link_id}",
            json=self._dump(data),
        )
        return self._load(CardExternalLink, payload)

    async def remove(self, card_id: int, link_id: int) -> None:
        await self._delete(f"/cards/{card_id}/external-links/{link_id}")
