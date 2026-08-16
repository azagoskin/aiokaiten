from __future__ import annotations

from ..models.user import User
from .base import BaseResource


class GroupAdminsResource(BaseResource):
    async def add(self, group_uid: str, user_id: int) -> User:
        payload = await self._post(f"/groups/{group_uid}/admins", json={"user_id": user_id})
        return User.model_validate(payload)

    async def list(self, group_uid: str) -> list[User]:
        data = await self._get(f"/groups/{group_uid}/admins")
        return [User.model_validate(item) for item in data]

    async def remove(self, group_uid: str, user_id: int) -> User:
        payload = await self._delete(f"/groups/{group_uid}/admins/{user_id}")
        return User.model_validate(payload)
