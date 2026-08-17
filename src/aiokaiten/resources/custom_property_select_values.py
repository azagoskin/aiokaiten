from __future__ import annotations

from typing import Any

from ..models.custom_property import (
    CustomPropertySelectValue,
    CustomPropertySelectValueCreate,
    CustomPropertySelectValueUpdate,
)
from .base import BaseResource


class CustomPropertySelectValuesResource(BaseResource):
    async def get(
        self, property_id: int, value_id: int
    ) -> CustomPropertySelectValue:
        data = await self._get(
            f"/company/custom-properties/{property_id}/select-values/{value_id}"
        )
        return self._load(CustomPropertySelectValue, data)

    async def list(
        self,
        property_id: int,
        *,
        v2_select_search: bool | None = None,
        query: str | None = None,
        order_by: str | None = None,
        ids: list[int] | None = None,
        conditions: list[str] | None = None,
        offset: int | None = None,
        limit: int | None = None,
    ) -> list[CustomPropertySelectValue]:
        params: dict[str, Any] = {
            "v2_select_search": v2_select_search,
            "query": query,
            "order_by": order_by,
            "ids": ids,
            "conditions": conditions,
            "offset": offset,
            "limit": limit,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = await self._get(
            f"/company/custom-properties/{property_id}/select-values",
            params=params,
        )
        return self._load_list(CustomPropertySelectValue, data)

    async def create(
        self, property_id: int, data: CustomPropertySelectValueCreate
    ) -> CustomPropertySelectValue:
        payload = await self._post(
            f"/company/custom-properties/{property_id}/select-values",
            json=self._dump(data),
        )
        return self._load(CustomPropertySelectValue, payload)

    async def update(
        self,
        property_id: int,
        value_id: int,
        data: CustomPropertySelectValueUpdate,
    ) -> CustomPropertySelectValue:
        payload = await self._patch(
            f"/company/custom-properties/{property_id}"
            f"/select-values/{value_id}",
            json=self._dump(data),
        )
        return self._load(CustomPropertySelectValue, payload)

    async def delete(
        self, property_id: int, value_id: int
    ) -> CustomPropertySelectValue:
        payload = await self._delete(
            f"/company/custom-properties/{property_id}/select-values/{value_id}"
        )
        return self._load(CustomPropertySelectValue, payload)
