from __future__ import annotations

from ..models.card_sla import CardSlaMeasurements
from .base import BaseResource


class CardSlaResource(BaseResource):
    async def get(self, card_id: int) -> CardSlaMeasurements:
        data = await self._get(f"/cards/{card_id}/sla-rules-measurements")
        return CardSlaMeasurements.model_validate(data)
