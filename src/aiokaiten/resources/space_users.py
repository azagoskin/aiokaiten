from __future__ import annotations

from typing import Any

from ..models.space_user_membership import (
    SpaceUserAccessRecord,
    SpaceUserInvite,
    SpaceUserInviteResult,
    SpaceUserMembership,
    SpaceUserRoleUpdate,
)
from .base import BaseResource


class SpaceUsersResource(BaseResource):
    async def list(
        self,
        space_id: int,
        *,
        include_inherited_access: bool | None = None,
        inactive: bool | None = None,
    ) -> list[SpaceUserMembership]:
        params: dict[str, Any] = {
            "include_inherited_access": include_inherited_access,
            "inactive": inactive,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = await self._get(f"/spaces/{space_id}/users", params=params)
        return self._load_list(SpaceUserMembership, data)

    async def get(self, space_id: int, user_id: int) -> SpaceUserMembership:
        data = await self._get(f"/spaces/{space_id}/users/{user_id}")
        return self._load(SpaceUserMembership, data)

    async def invite(
        self, space_id: int, data: SpaceUserInvite
    ) -> SpaceUserInviteResult:
        payload = await self._post(
            f"/spaces/{space_id}/users", json=self._dump(data)
        )
        return self._load(SpaceUserInviteResult, payload)

    async def update(
        self, space_id: int, user_id: int, data: SpaceUserRoleUpdate
    ) -> SpaceUserAccessRecord:
        payload = await self._patch(
            f"/spaces/{space_id}/users/{user_id}", json=self._dump(data)
        )
        return self._load(SpaceUserAccessRecord, payload)

    async def remove(
        self, space_id: int, user_id: int
    ) -> SpaceUserAccessRecord:
        payload = await self._delete(f"/spaces/{space_id}/users/{user_id}")
        return self._load(SpaceUserAccessRecord, payload)
