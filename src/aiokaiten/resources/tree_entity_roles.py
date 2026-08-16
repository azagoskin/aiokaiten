from __future__ import annotations

from ..models.tree_entity import TreeEntityRole
from .base import BaseResource


class TreeEntityRolesResource(BaseResource):
    async def list(self) -> list[TreeEntityRole]:
        data = await self._get("/tree-entity-roles")
        return [TreeEntityRole.model_validate(item) for item in data]
