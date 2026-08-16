from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(kw_only=True)
class CardSlaMeasurements:
    calendars: list[dict[str, Any]] = field(default_factory=list)
    rules_time_data: list[dict[str, Any]] = field(
        default_factory=list, metadata={"data_key": "rulesTimeData"}
    )
