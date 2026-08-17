from __future__ import annotations

from collections.abc import Callable
from dataclasses import fields
from typing import Any, TypeVar, cast

import pydantic
from pydantic import ConfigDict, TypeAdapter

T = TypeVar("T")

_type_adapters: dict[type, TypeAdapter[Any]] = {}


def _alias_generator(model_cls: type) -> Callable[[str], str] | None:
    aliases = {
        f.name: f.metadata["data_key"]
        for f in fields(model_cls)
        if "data_key" in f.metadata
    }
    if not aliases:
        return None
    return lambda name: aliases.get(name, name)


def _build_type_adapter(model_cls: type) -> TypeAdapter[Any]:
    """Строит ``TypeAdapter`` поверх pydantic-датакласса на базе
    ``model_cls``.

    ``pydantic.dataclasses.dataclass(cls, ...)`` не мутирует
    ``cls`` — возвращает новый класс-наследник ``cls`` с
    валидацией. Инстансы этого нового класса остаются инстансами
    исходного ``model_cls`` (``isinstance`` проходит), так что
    объект, который получает пользователь, неотличим от того, что
    вернул бы marshmallow-бэкенд.
    """
    alias_generator = _alias_generator(model_cls)
    config = ConfigDict(
        extra="ignore", populate_by_name=True, alias_generator=alias_generator
    )
    pydantic_dataclass = pydantic.dataclasses.dataclass(
        model_cls, config=config
    )
    return TypeAdapter(pydantic_dataclass)


def _type_adapter(model_cls: type) -> TypeAdapter[Any]:
    adapter = _type_adapters.get(model_cls)
    if adapter is None:
        adapter = _build_type_adapter(model_cls)
        _type_adapters[model_cls] = adapter
    return adapter


class PydanticCodec:
    """Кодек на базе ``pydantic.TypeAdapter`` поверх
    stdlib-датаклассов моделей."""

    def load(self, model_cls: type[T], data: Any) -> T:
        adapter = _type_adapter(model_cls)
        return cast(T, adapter.validate_python(data))

    def dump(self, obj: Any) -> dict[str, Any]:
        adapter = _type_adapter(type(obj))
        return cast(
            "dict[str, Any]", adapter.dump_python(obj, exclude_none=True)
        )
