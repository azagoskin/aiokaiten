from __future__ import annotations

from typing import Any

from ..models.user import User
from .base import BaseResource


class GroupUsersResource(BaseResource):
    async def add(
        self,
        group_uid: str,
        user_id: int,
        *,
        request_id: str | None = None,
        operator_comment: str | None = None,
    ) -> User:
        json: dict[str, Any] = {
            "user_id": user_id,
            "request_id": request_id,
            "operator_comment": operator_comment,
        }
        json = {k: v for k, v in json.items() if v is not None}
        payload = await self._post(f"/groups/{group_uid}/users", json=json)
        return User.model_validate(payload)

    async def list(self, group_uid: str) -> list[User]:
        data = await self._get(f"/groups/{group_uid}/users")
        return [User.model_validate(item) for item in data]

    async def remove(self, group_uid: str, user_id: int) -> User:
        payload = await self._delete(f"/groups/{group_uid}/users/{user_id}")
        return User.model_validate(payload)
