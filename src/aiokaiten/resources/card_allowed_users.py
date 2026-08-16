from __future__ import annotations

from typing import Any, Literal

from ..models.user import User
from ..pagination import DEFAULT_PAGE_SIZE
from .base import BaseResource


class CardAllowedUsersResource(BaseResource):
    async def list(
        self,
        card_id: int,
        *,
        limit: int = DEFAULT_PAGE_SIZE,
        offset: int = 0,
        type: Literal["sd-owners", "virtual-users", "mention"] | None = None,
        search: str | None = None,
        order_by: str | None = None,
        role: int | None = None,
    ) -> list[User]:
        params: dict[str, Any] = {
            "limit": limit,
            "offset": offset,
            "type": type,
            "search": search,
            "orderBy": order_by,
            "role": role,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = await self._get(f"/cards/{card_id}/allowed-users", params=params)
        return [User.model_validate(item) for item in data]
