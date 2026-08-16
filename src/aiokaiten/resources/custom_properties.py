from __future__ import annotations

from typing import Any

from ..models.custom_property import CustomProperty, CustomPropertyCreate, CustomPropertyUpdate
from .base import BaseResource


class CustomPropertiesResource(BaseResource):
    async def get(self, property_id: int) -> CustomProperty:
        data = await self._get(f"/company/custom-properties/{property_id}")
        return CustomProperty.model_validate(data)

    async def list(
        self,
        *,
        include_values: bool | None = None,
        include_author: bool | None = None,
        compact: bool | None = None,
        load_by_ids: bool | None = None,
        ids: list[int] | None = None,
        offset: int | None = None,
        limit: int | None = None,
        order_by: str | None = None,
        order_direction: str | None = None,
        query: str | None = None,
    ) -> list[CustomProperty]:
        params: dict[str, Any] = {
            "include_values": include_values,
            "include_author": include_author,
            "compact": compact,
            "load_by_ids": load_by_ids,
            "ids": ids,
            "offset": offset,
            "limit": limit,
            "order_by": order_by,
            "order_direction": order_direction,
            "query": query,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = await self._get("/company/custom-properties", params=params)
        return [CustomProperty.model_validate(item) for item in data]

    async def create(self, data: CustomPropertyCreate) -> CustomProperty:
        payload = await self._post(
            "/company/custom-properties", json=data.model_dump(exclude_none=True)
        )
        return CustomProperty.model_validate(payload)

    async def update(self, property_id: int, data: CustomPropertyUpdate) -> CustomProperty:
        payload = await self._patch(
            f"/company/custom-properties/{property_id}", json=data.model_dump(exclude_none=True)
        )
        return CustomProperty.model_validate(payload)

    async def delete(self, property_id: int) -> CustomProperty:
        payload = await self._delete(f"/company/custom-properties/{property_id}")
        return CustomProperty.model_validate(payload)
