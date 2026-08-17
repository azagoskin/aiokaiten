from __future__ import annotations

from collections.abc import AsyncIterator
from typing import Any

from ..models.timesheet import TimeLogEntry
from ..pagination import DEFAULT_PAGE_SIZE, paginate
from .base import BaseResource


class TimesheetResource(BaseResource):
    async def list(
        self,
        *,
        date_from: str,
        date_to: str,
        limit: int = DEFAULT_PAGE_SIZE,
        offset: int = 0,
        tag_ids: str | None = None,
        user_ids: str | None = None,
        group_ids: str | None = None,
        space_ids: str | None = None,
        board_ids: str | None = None,
        column_ids: str | None = None,
        card_ids: str | None = None,
        visible_column_ids: str | None = None,
        condition: int | None = None,
        # 0 = без группировки, 1 = по пользователю, 2 = по карточке
        group_by: int | None = None,
        time_precision: int | None = None,
        time_unit: int | None = None,
        with_daily_distribution: int | None = None,
        only_general_sum: int | None = None,
        **extra_filters: Any,
    ) -> list[TimeLogEntry]:
        """Записи трудозатрат за период ``[date_from, date_to]``
        (формат YYYY-MM-DD)."""
        params: dict[str, Any] = {
            "from": date_from,
            "to": date_to,
            "limit": limit,
            "offset": offset,
            "tag_ids": tag_ids,
            "user_ids": user_ids,
            "group_ids": group_ids,
            "space_ids": space_ids,
            "board_ids": board_ids,
            "column_ids": column_ids,
            "card_ids": card_ids,
            "visible_column_ids": visible_column_ids,
            "condition": condition,
            "group_by": group_by,
            "time_precision": time_precision,
            "time_unit": time_unit,
            "with_daily_distribution": with_daily_distribution,
            "only_general_sum": only_general_sum,
            **extra_filters,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = await self._get("/time-logs", params=params)
        return self._load_list(TimeLogEntry, data)

    def iter_all(
        self,
        *,
        date_from: str,
        date_to: str,
        page_size: int = DEFAULT_PAGE_SIZE,
        **filters: Any,
    ) -> AsyncIterator[TimeLogEntry]:
        async def fetch_page(offset: int, limit: int) -> list[TimeLogEntry]:
            return await self.list(
                date_from=date_from,
                date_to=date_to,
                offset=offset,
                limit=limit,
                **filters,
            )

        return paginate(fetch_page, page_size=page_size)
