from __future__ import annotations

from collections.abc import AsyncIterator
from typing import Any

from ..models.user import SpaceUser, User, UserUpdate
from ..pagination import DEFAULT_PAGE_SIZE, paginate
from .base import BaseResource


class UsersResource(BaseResource):
    async def me(self) -> User:
        data = await self._get("/users/current")
        return self._load(User, data)

    async def list_for_space(self, space_id: int) -> list[SpaceUser]:
        data = await self._get(f"/spaces/{space_id}/users")
        return self._load_list(SpaceUser, data)

    async def update(self, user_id: int, data: UserUpdate) -> User:
        payload = await self._patch(f"/users/{user_id}", json=self._dump(data))
        return self._load(User, payload)

    # NB: методы ниже объявлены последними, потому что их имя
    # (`list`) иначе перекрыло бы встроенный `list` для любой
    # аннотации на уровне тела класса, написанной после них.
    async def list(
        self,
        *,
        limit: int = DEFAULT_PAGE_SIZE,
        offset: int = 0,
        query: str | None = None,
        include_inactive: bool | None = None,
        **extra_filters: Any,
    ) -> list[User]:
        params: dict[str, Any] = {
            "limit": limit,
            "offset": offset,
            "query": query,
            "include_inactive": include_inactive,
            **extra_filters,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = await self._get("/users", params=params)
        return self._load_list(User, data)

    def iter_all(
        self, *, page_size: int = DEFAULT_PAGE_SIZE, **filters: Any
    ) -> AsyncIterator[User]:
        async def fetch_page(offset: int, limit: int) -> list[User]:
            return await self.list(offset=offset, limit=limit, **filters)

        return paginate(fetch_page, page_size=page_size)
