from __future__ import annotations

from typing import Any

from ..models.custom_directory import (
    CustomDirectoryRecord,
    CustomDirectoryRecordCard,
    CustomDirectoryRecordCreate,
    CustomDirectoryRecordUpdate,
)
from .base import BaseResource

_BASE_PATH = "/company/custom-directories"


class CustomDirectoryRecordsResource(BaseResource):
    """Записи пользовательских справочников (BETA)."""

    async def create(
        self,
        directory_id: str,
        data: CustomDirectoryRecordCreate,
        *,
        response_profile: str | None = None,
    ) -> CustomDirectoryRecord:
        """``response_profile``: none | summary | details | full
        (управляет объёмом ответа, ``none`` возвращает только
        ``id``)."""
        params = (
            {"response_profile": response_profile}
            if response_profile is not None
            else None
        )
        payload = await self._transport.request(
            "POST",
            f"{_BASE_PATH}/{directory_id}/records",
            json=self._dump(data),
            params=params,
        )
        return self._load(CustomDirectoryRecord, payload)

    async def get(
        self, directory_id: str, record_id: str, *, profile: str | None = None
    ) -> CustomDirectoryRecord:
        params = {"profile": profile} if profile is not None else None
        data = await self._get(
            f"{_BASE_PATH}/{directory_id}/records/{record_id}", params=params
        )
        return self._load(CustomDirectoryRecord, data)

    async def update(
        self,
        directory_id: str,
        record_id: str,
        data: CustomDirectoryRecordUpdate,
        *,
        response_profile: str | None = None,
    ) -> CustomDirectoryRecord:
        params = (
            {"response_profile": response_profile}
            if response_profile is not None
            else None
        )
        payload = await self._transport.request(
            "PATCH",
            f"{_BASE_PATH}/{directory_id}/records/{record_id}",
            json=self._dump(data),
            params=params,
        )
        return self._load(CustomDirectoryRecord, payload)

    async def delete(self, directory_id: str, record_id: str) -> None:
        """Мягкое удаление записи (condition=removed)."""
        await self._delete(f"{_BASE_PATH}/{directory_id}/records/{record_id}")

    async def linked_cards(
        self,
        directory_id: str,
        record_id: str,
        *,
        limit: int | None = None,
        offset: int | None = None,
        filter: str | None = None,
    ) -> list[CustomDirectoryRecordCard]:
        """``filter`` — JSON-фильтр карточек, закодированный
        в base64."""
        params: dict[str, Any] = {
            "limit": limit,
            "offset": offset,
            "filter": filter,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = await self._get(
            f"{_BASE_PATH}/{directory_id}/records/{record_id}/cards",
            params=params,
        )
        return self._load_list(CustomDirectoryRecordCard, data)

    async def list(
        self,
        directory_id: str,
        *,
        limit: int | None = None,
        offset: int | None = None,
        query: str | None = None,
        profile: str | None = None,
        include_values: bool | None = None,
        include_author: bool | None = None,
        conditions: list[str] | None = None,
        filters: dict[str, Any] | None = None,
        filter_operator: str | None = None,
    ) -> list[CustomDirectoryRecord]:
        params: dict[str, Any] = {
            "limit": limit,
            "offset": offset,
            "query": query,
            "profile": profile,
            "include_values": include_values,
            "include_author": include_author,
            "conditions": conditions,
            "filters": filters,
            "filter_operator": filter_operator,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = await self._get(
            f"{_BASE_PATH}/{directory_id}/records", params=params
        )
        return self._load_list(CustomDirectoryRecord, data)
