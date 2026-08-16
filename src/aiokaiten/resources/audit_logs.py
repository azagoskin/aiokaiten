from __future__ import annotations

from collections.abc import AsyncIterator
from typing import Any

from ..models.audit_log import AuditLogEvent
from ..pagination import DEFAULT_PAGE_SIZE, paginate
from .base import BaseResource


class AuditLogsResource(BaseResource):
    async def list(
        self,
        *,
        from_: str | None = None,
        to: str | None = None,
        author_id: int | None = None,
        author_uid: str | None = None,
        categories: str | None = None,
        actions: str | None = None,
        event_id: str | None = None,
        limit: int = DEFAULT_PAGE_SIZE,
        offset: int = 0,
    ) -> list[AuditLogEvent]:
        params: dict[str, Any] = {
            "from": from_,
            "to": to,
            "author_id": author_id,
            "author_uid": author_uid,
            "categories": categories,
            "actions": actions,
            "id": event_id,
            "limit": limit,
            "offset": offset,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = await self._get("/audit-logs", params=params)
        return [AuditLogEvent.model_validate(item) for item in data]

    def iter_all(
        self, *, page_size: int = DEFAULT_PAGE_SIZE, **filters: Any
    ) -> AsyncIterator[AuditLogEvent]:
        async def fetch_page(offset: int, limit: int) -> list[AuditLogEvent]:
            return await self.list(offset=offset, limit=limit, **filters)

        return paginate(fetch_page, page_size=page_size)
