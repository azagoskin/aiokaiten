from __future__ import annotations

from ..models.checklist import ChecklistCard
from .base import BaseResource


class ChecklistsResource(BaseResource):
    async def cards(self, checklist_id: int, *, only_shared_cards: bool) -> list[ChecklistCard]:
        """Возвращает карточки, содержащие указанный чек-лист."""
        data = await self._get(
            f"/checklists/{checklist_id}",
            params={"only_shared_cards": only_shared_cards},
        )
        return [ChecklistCard.model_validate(item) for item in data]
