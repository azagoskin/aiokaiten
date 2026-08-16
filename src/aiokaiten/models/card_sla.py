from __future__ import annotations

from typing import Any

from pydantic import Field

from .base import KaitenModel


class CardSlaMeasurements(KaitenModel):
    calendars: list[dict[str, Any]] = []
    rules_time_data: list[dict[str, Any]] = Field(default_factory=list, alias="rulesTimeData")
