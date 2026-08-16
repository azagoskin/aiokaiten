from __future__ import annotations

from typing import Any

from ..models.custom_directory import (
    CustomDirectoryField,
    CustomDirectoryFieldCreate,
    CustomDirectoryFieldUpdate,
)
from .base import BaseResource

_BASE_PATH = "/company/custom-directories"


class CustomDirectoryFieldsResource(BaseResource):
    """Поля пользовательских справочников (BETA)."""

    async def create(
        self, directory_id: str, data: CustomDirectoryFieldCreate
    ) -> CustomDirectoryField:
        payload = await self._post(
            f"{_BASE_PATH}/{directory_id}/fields", json=data.model_dump(exclude_none=True)
        )
        return CustomDirectoryField.model_validate(payload)

    async def list(
        self,
        directory_id: str,
        *,
        include_author: bool | None = None,
        conditions: list[str] | None = None,
    ) -> list[CustomDirectoryField]:
        params: dict[str, Any] = {
            "include_author": include_author,
            "conditions": conditions,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = await self._get(f"{_BASE_PATH}/{directory_id}/fields", params=params)
        return [CustomDirectoryField.model_validate(item) for item in data]

    async def get(self, directory_id: str, field_id: str) -> CustomDirectoryField:
        data = await self._get(f"{_BASE_PATH}/{directory_id}/fields/{field_id}")
        return CustomDirectoryField.model_validate(data)

    async def update(
        self, directory_id: str, field_id: str, data: CustomDirectoryFieldUpdate
    ) -> CustomDirectoryField:
        payload = await self._patch(
            f"{_BASE_PATH}/{directory_id}/fields/{field_id}",
            json=data.model_dump(exclude_none=True),
        )
        return CustomDirectoryField.model_validate(payload)

    async def delete(self, directory_id: str, field_id: str) -> None:
        """Мягкое удаление поля (condition=removed)."""
        await self._delete(f"{_BASE_PATH}/{directory_id}/fields/{field_id}")
