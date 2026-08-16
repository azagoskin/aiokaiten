from __future__ import annotations

from ..models.card_blocker_category import CardBlockerCategory, CardBlockerCategoryCreate
from .base import BaseResource


class CardBlockerCategoriesResource(BaseResource):
    """Категории причин блокировки. Не привязаны к конкретной карточке — только к блокировке
    (``blocker_id``) при создании/удалении, список категорий общий для компании."""

    async def add(
        self, blocker_id: int, data: CardBlockerCategoryCreate
    ) -> CardBlockerCategory:
        payload = await self._post(
            f"/blockers/{blocker_id}/categories", json=data.model_dump(exclude_none=True)
        )
        return CardBlockerCategory.model_validate(payload)

    async def list(self) -> list[CardBlockerCategory]:
        data = await self._get("/categories")
        return [CardBlockerCategory.model_validate(item) for item in data]

    async def remove(self, blocker_id: int, category_uid: str) -> None:
        await self._delete(f"/blockers/{blocker_id}/categories/{category_uid}")
