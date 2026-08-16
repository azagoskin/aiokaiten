from __future__ import annotations

from collections.abc import AsyncIterator
from typing import Any

from ..models.company_user import CompanyUser, CompanyUserUpdate
from ..pagination import DEFAULT_PAGE_SIZE, paginate
from .base import BaseResource


class CompanyUsersResource(BaseResource):
    async def list(
        self,
        *,
        limit: int = DEFAULT_PAGE_SIZE,
        offset: int = 0,
        query: str | None = None,
        invites_only: bool | None = None,
        with_transfer_access_status: bool | None = None,
        for_members_section: bool | None = None,
        owner_only: bool | None = None,
        only_paid: bool | None = None,
        only_records_count: bool | None = None,
        only_virtual: bool | None = None,
        access_type_permissions: str | None = None,
        sd_access_type: str | None = None,
        take_licence: str | None = None,
        temporarily_inactive_status: str | None = None,
        group_ids: list[int] | None = None,
        permissions: list[str] | None = None,
    ) -> list[CompanyUser]:
        params: dict[str, Any] = {
            "limit": limit,
            "offset": offset,
            "query": query,
            "invitesOnly": invites_only,
            "withTransferAccessStatus": with_transfer_access_status,
            "for_members_section": for_members_section,
            "owner_only": owner_only,
            "only_paid": only_paid,
            "only_records_count": only_records_count,
            "only_virtual": only_virtual,
            "access_type_permissions": access_type_permissions,
            "sd_access_type": sd_access_type,
            "take_licence": take_licence,
            "temporarily_inactive_status": temporarily_inactive_status,
            "group_ids": group_ids,
            "permissions": permissions,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = await self._get("/company/users", params=params)
        return [CompanyUser.model_validate(item) for item in data]

    def iter_all(
        self, *, page_size: int = DEFAULT_PAGE_SIZE, **filters: Any
    ) -> AsyncIterator[CompanyUser]:
        async def fetch_page(offset: int, limit: int) -> list[CompanyUser]:
            return await self.list(offset=offset, limit=limit, **filters)

        return paginate(fetch_page, page_size=page_size)

    async def update(self, user_id: int, data: CompanyUserUpdate) -> CompanyUser:
        payload = await self._patch(
            f"/company/users/{user_id}", json=data.model_dump(exclude_none=True)
        )
        return CompanyUser.model_validate(payload)

    async def remove_virtual(self, user_id: int) -> int:
        """Удаляет виртуального пользователя. Возвращает ID удалённого пользователя."""
        payload = await self._delete(f"/company/users/{user_id}")
        return int(payload["id"])
