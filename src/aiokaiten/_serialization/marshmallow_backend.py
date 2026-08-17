from __future__ import annotations

from typing import Any, TypeVar, cast

import marshmallow
import marshmallow_dataclass

T = TypeVar("T")

_schemas: dict[type, marshmallow.Schema] = {}


class _ExcludeUnknownSchema(marshmallow.Schema):
    class Meta:
        unknown = marshmallow.EXCLUDE


def _schema(model_cls: type) -> marshmallow.Schema:
    schema = _schemas.get(model_cls)
    if schema is None:
        schema_cls = marshmallow_dataclass.class_schema(
            model_cls, base_schema=_ExcludeUnknownSchema
        )
        schema = schema_cls()
        _schemas[model_cls] = schema
    return schema


def _strip_none(value: Any) -> Any:
    if isinstance(value, dict):
        return {k: _strip_none(v) for k, v in value.items() if v is not None}
    if isinstance(value, list):
        return [_strip_none(v) for v in value]
    return value


class MarshmallowCodec:
    """Кодек на базе ``marshmallow-dataclass``.

    ``.load()`` возвращает инстанс того же датакласса, что и
    передан в модели — marshmallow-dataclass строит схему вокруг
    обычного stdlib-датакласса, не требуя отдельного объектного
    представления.
    """

    def load(self, model_cls: type[T], data: Any) -> T:
        return cast(T, _schema(model_cls).load(data))

    def dump(self, obj: Any) -> dict[str, Any]:
        data = _schema(type(obj)).dump(obj)
        return cast("dict[str, Any]", _strip_none(data))
