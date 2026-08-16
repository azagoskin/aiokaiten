from __future__ import annotations

from typing import Any

from ..models.card_time_log import CardTimeLog, CardTimeLogCreate, CardTimeLogUpdate
from .base import BaseResource


class CardTimeLogsResource(BaseResource):
    async def list(
        self,
        card_id: int,
        *,
        for_date: str | None = None,
        personal: bool | None = None,
    ) -> list[CardTimeLog]:
        params: dict[str, Any] = {"for_date": for_date, "personal": personal}
        params = {k: v for k, v in params.items() if v is not None}
        data = await self._get(f"/cards/{card_id}/time-logs", params=params)
        return [CardTimeLog.model_validate(item) for item in data]

    async def add(self, card_id: int, data: CardTimeLogCreate) -> CardTimeLog:
        payload = await self._post(
            f"/cards/{card_id}/time-logs", json=data.model_dump(exclude_none=True)
        )
        return CardTimeLog.model_validate(payload)

    async def update(self, card_id: int, time_log_id: int, data: CardTimeLogUpdate) -> CardTimeLog:
        payload = await self._patch(
            f"/cards/{card_id}/time-logs/{time_log_id}", json=data.model_dump(exclude_none=True)
        )
        return CardTimeLog.model_validate(payload)

    async def remove(self, card_id: int, time_log_id: int) -> None:
        await self._delete(f"/cards/{card_id}/time-logs/{time_log_id}")
