from __future__ import annotations

from typing import Any

from ..models.custom_property import (
    CustomPropertyCatalogValue,
    CustomPropertyCatalogValueCreate,
    CustomPropertyCatalogValueUpdate,
)
from .base import BaseResource


class CustomPropertyCatalogValuesResource(BaseResource):
    async def get(
        self, property_id: int, value_id: int
    ) -> CustomPropertyCatalogValue:
        data = await self._get(
            f"/company/custom-properties/{property_id}"
            f"/catalog-values/{value_id}"
        )
        return self._load(CustomPropertyCatalogValue, data)

    async def list(
        self,
        property_id: int,
        *,
        query: str | None = None,
        conditions: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
    ) -> list[CustomPropertyCatalogValue]:
        params: dict[str, Any] = {
            "query": query,
            "conditions": conditions,
            "limit": limit,
            "offset": offset,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = await self._get(
            f"/company/custom-properties/{property_id}/catalog-values",
            params=params,
        )
        return self._load_list(CustomPropertyCatalogValue, data)

    async def create(
        self, property_id: int, data: CustomPropertyCatalogValueCreate
    ) -> CustomPropertyCatalogValue:
        payload = await self._post(
            f"/company/custom-properties/{property_id}/catalog-values",
            json=self._dump(data),
        )
        return self._load(CustomPropertyCatalogValue, payload)

    async def update(
        self,
        property_id: int,
        value_id: int,
        data: CustomPropertyCatalogValueUpdate,
    ) -> CustomPropertyCatalogValue:
        payload = await self._patch(
            f"/company/custom-properties/{property_id}"
            f"/catalog-values/{value_id}",
            json=self._dump(data),
        )
        return self._load(CustomPropertyCatalogValue, payload)

    async def delete(
        self, property_id: int, value_id: int
    ) -> CustomPropertyCatalogValue:
        payload = await self._delete(
            f"/company/custom-properties/{property_id}"
            f"/catalog-values/{value_id}"
        )
        return self._load(CustomPropertyCatalogValue, payload)
