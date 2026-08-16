from __future__ import annotations

from typing import Any

from .base import KaitenModel


class AuditLogEvent(KaitenModel):
    id: str
    app_name: str | None = None
    company_uid: str | None = None
    author_id: int | None = None
    author_uid: str | None = None
    author_username: str | None = None
    author_remote_address: str | None = None
    author: dict[str, Any] | None = None
    category: str
    action: str
    message: str
    details: dict[str, Any] | None = None
    created: str
