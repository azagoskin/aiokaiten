from __future__ import annotations

from typing import Any

from ..models.custom_directory import (
    CustomDirectory,
    CustomDirectoryCreate,
    CustomDirectoryUpdate,
)
from .base import BaseResource

_BASE_PATH = "/company/custom-directories"


class CustomDirectoriesResource(BaseResource):
    """Пользовательские справочники (BETA)."""

    async def create(self, data: CustomDirectoryCreate) -> CustomDirectory:
        payload = await self._post(_BASE_PATH, json=data.model_dump(exclude_none=True))
        return CustomDirectory.model_validate(payload)

    async def list(
        self,
        *,
        include_fields: bool | None = None,
        include_author: bool | None = None,
        include_records_count: bool | None = None,
        limit: int | None = None,
        offset: int | None = None,
        query: str | None = None,
        conditions: list[str] | None = None,
    ) -> list[CustomDirectory]:
        params: dict[str, Any] = {
            "include_fields": include_fields,
            "include_author": include_author,
            "include_records_count": include_records_count,
            "limit": limit,
            "offset": offset,
            "query": query,
            "conditions": conditions,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = await self._get(_BASE_PATH, params=params)
        return [CustomDirectory.model_validate(item) for item in data]

    async def get(self, directory_id: str) -> CustomDirectory:
        data = await self._get(f"{_BASE_PATH}/{directory_id}")
        return CustomDirectory.model_validate(data)

    async def update(self, directory_id: str, data: CustomDirectoryUpdate) -> CustomDirectory:
        payload = await self._patch(
            f"{_BASE_PATH}/{directory_id}", json=data.model_dump(exclude_none=True)
        )
        return CustomDirectory.model_validate(payload)

    async def delete(self, directory_id: str) -> None:
        """Мягкое удаление (condition=removed). Недоступно, если у справочника есть
        активные привязанные пользовательские свойства."""
        await self._delete(f"{_BASE_PATH}/{directory_id}")
