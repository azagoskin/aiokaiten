from __future__ import annotations

from ..models.custom_property import (
    CustomPropertyCollectiveVoteValue,
    CustomPropertyCollectiveVoteValueCreate,
    CustomPropertyCollectiveVoteValueUpdate,
)
from .base import BaseResource


class CustomPropertyCollectiveVoteValuesResource(BaseResource):
    async def list(
        self, card_id: int, property_id: int
    ) -> list[CustomPropertyCollectiveVoteValue]:
        data = await self._get(
            f"/cards/{card_id}/custom-properties/{property_id}"
            f"/collective-vote-values"
        )
        return self._load_list(CustomPropertyCollectiveVoteValue, data)

    async def create(
        self,
        card_id: int,
        property_id: int,
        data: CustomPropertyCollectiveVoteValueCreate,
    ) -> CustomPropertyCollectiveVoteValue:
        payload = await self._post(
            f"/cards/{card_id}/custom-properties/{property_id}"
            f"/collective-vote-values",
            json=self._dump(data),
        )
        return self._load(CustomPropertyCollectiveVoteValue, payload)

    async def update(
        self,
        card_id: int,
        property_id: int,
        value_id: int,
        data: CustomPropertyCollectiveVoteValueUpdate,
    ) -> CustomPropertyCollectiveVoteValue:
        payload = await self._patch(
            f"/cards/{card_id}/custom-properties/{property_id}"
            f"/collective-vote-values/{value_id}",
            json=self._dump(data),
        )
        return self._load(CustomPropertyCollectiveVoteValue, payload)

    async def delete(
        self, card_id: int, property_id: int, value_id: int
    ) -> CustomPropertyCollectiveVoteValue:
        payload = await self._delete(
            f"/cards/{card_id}/custom-properties/{property_id}"
            f"/collective-vote-values/{value_id}"
        )
        return self._load(CustomPropertyCollectiveVoteValue, payload)
