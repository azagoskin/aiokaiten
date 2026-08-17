from __future__ import annotations

from typing import Any, Protocol, TypeVar

T = TypeVar("T")


class Codec(Protocol):
    """Общий интерфейс сериализации моделей, за которым скрыт
    конкретный бэкенд (pydantic или marshmallow-dataclass)."""

    def load(self, model_cls: type[T], data: Any) -> T: ...

    def dump(self, obj: Any) -> dict[str, Any]: ...
