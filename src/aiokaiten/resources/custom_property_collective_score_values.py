from __future__ import annotations

from ..models.custom_property import (
    CustomPropertyCollectiveScoreValue,
    CustomPropertyCollectiveScoreValueCreate,
    CustomPropertyCollectiveScoreValueUpdate,
)
from .base import BaseResource


class CustomPropertyCollectiveScoreValuesResource(BaseResource):
    async def list(
        self, card_id: int, property_id: int
    ) -> list[CustomPropertyCollectiveScoreValue]:
        data = await self._get(
            f"/cards/{card_id}/custom-properties/{property_id}/collective-score-values"
        )
        return [CustomPropertyCollectiveScoreValue.model_validate(item) for item in data]

    async def create(
        self, card_id: int, property_id: int, data: CustomPropertyCollectiveScoreValueCreate
    ) -> CustomPropertyCollectiveScoreValue:
        payload = await self._post(
            f"/cards/{card_id}/custom-properties/{property_id}/collective-score-values",
            json=data.model_dump(exclude_none=True),
        )
        return CustomPropertyCollectiveScoreValue.model_validate(payload)

    async def update(
        self,
        card_id: int,
        property_id: int,
        value_id: int,
        data: CustomPropertyCollectiveScoreValueUpdate,
    ) -> CustomPropertyCollectiveScoreValue:
        payload = await self._patch(
            f"/cards/{card_id}/custom-properties/{property_id}/collective-score-values/{value_id}",
            json=data.model_dump(exclude_none=True),
        )
        return CustomPropertyCollectiveScoreValue.model_validate(payload)
