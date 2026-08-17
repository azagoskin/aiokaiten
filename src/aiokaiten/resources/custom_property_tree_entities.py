from __future__ import annotations

from ..models.custom_property import (
    CustomPropertyRef,
    CustomPropertyTreeEntity,
    CustomPropertyTreeEntityCreate,
)
from .base import BaseResource


class CustomPropertyTreeEntitiesResource(BaseResource):
    async def list(self, property_id: int) -> list[CustomPropertyTreeEntity]:
        data = await self._get(
            f"/company/custom-properties/{property_id}/tree-entities"
        )
        return self._load_list(CustomPropertyTreeEntity, data)

    async def add(
        self, property_id: int, data: CustomPropertyTreeEntityCreate
    ) -> CustomPropertyRef:
        payload = await self._post(
            f"/company/custom-properties/{property_id}/tree-entities",
            json=self._dump(data),
        )
        return self._load(CustomPropertyRef, payload)

    async def delete(self, property_id: int, uid: str) -> CustomPropertyRef:
        payload = await self._delete(
            f"/company/custom-properties/{property_id}/tree-entities/{uid}"
        )
        return self._load(CustomPropertyRef, payload)
