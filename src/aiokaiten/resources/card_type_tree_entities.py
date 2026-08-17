from __future__ import annotations

from ..models.tree_entity import TreeEntity
from .base import BaseResource


class CardTypeTreeEntitiesResource(BaseResource):
    async def add(self, type_id: int, tree_entity_uid: str) -> int:
        """Привязывает узел дерева пространств к типу карточки.
        Возвращает ID типа карточки."""
        payload = await self._post(
            f"/card-types/{type_id}/tree-entities",
            json={"tree_entity_uid": tree_entity_uid},
        )
        return int(payload["id"])

    async def list(self, type_id: int) -> list[TreeEntity]:
        data = await self._get(f"/card-types/{type_id}/tree-entities")
        return self._load_list(TreeEntity, data)

    async def delete(self, type_id: int, uid: str) -> int:
        """Отвязывает узел дерева пространств от типа карточки.
        Возвращает ID типа карточки."""
        payload = await self._delete(
            f"/card-types/{type_id}/tree-entities/{uid}"
        )
        return int(payload["id"])
