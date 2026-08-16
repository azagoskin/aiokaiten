from __future__ import annotations

from ..models.user_role import UserRole, UserRoleCreate, UserRoleUpdate
from .base import BaseResource


class UserRolesResource(BaseResource):
    async def list(self) -> list[UserRole]:
        data = await self._get("/user-roles")
        return [UserRole.model_validate(item) for item in data]

    async def get(self, role_id: int) -> UserRole:
        data = await self._get(f"/user-roles/{role_id}")
        return UserRole.model_validate(data)

    async def create(self, data: UserRoleCreate) -> UserRole:
        payload = await self._post("/user-roles", json=data.model_dump(exclude_none=True))
        return UserRole.model_validate(payload)

    async def update(self, role_id: int, data: UserRoleUpdate) -> UserRole:
        payload = await self._patch(
            f"/user-roles/{role_id}", json=data.model_dump(exclude_none=True)
        )
        return UserRole.model_validate(payload)

    async def delete(self, role_id: int, *, replace_role_id: int) -> UserRole:
        payload = await self._delete(
            f"/user-roles/{role_id}", json={"replace_role_id": replace_role_id}
        )
        return UserRole.model_validate(payload)
