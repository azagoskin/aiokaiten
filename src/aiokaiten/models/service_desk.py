from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ServiceDeskService:
    id: int
    name: str
    fields_settings: dict[str, Any] | None = None
    archived: bool = False
    lng: str | None = None
    email_settings: int | None = None
    type_id: int | None = None
    email_key: int | None = None
    board_id: int | None = None
    column_id: int | None = None
    lane_id: int | None = None
    display_status: str | None = None
    template_description: str | None = None
    settings: dict[str, Any] | None = None
    allow_to_add_external_recipients: bool = False
    column: dict[str, Any] | None = None
    board: dict[str, Any] | None = None
    lane: dict[str, Any] | None = None
    voteCustomProperty: dict[str, Any] | None = None
