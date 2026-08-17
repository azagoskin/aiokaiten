"""Checks that every *required* property in the spec's request
JSON Schema for an operation has a matching field on the
``*Create``/``*Update`` dataclass our resource method accepts,
and that the field survives a dump (i.e. isn't dropped as None
while spec marks it required).
"""

from __future__ import annotations

import dataclasses

import pytest
from spec_support import (
    ResourceMethod,
    SpecOperation,
    build_model_instance,
    match_operations,
    spec_required_properties,
)

from aiokaiten import models as models_module

REQUEST_CHECKS = [
    (op, rm)
    for op, rm in match_operations().matched
    if op.request_schema and rm.request_model
]


def _test_id(pair: tuple[SpecOperation, ResourceMethod]) -> str:
    op, rm = pair
    return f"{op.group}::{op.op_name}::{rm.request_model}"


@pytest.mark.parametrize(
    "pair", REQUEST_CHECKS, ids=[_test_id(p) for p in REQUEST_CHECKS]
)
def test_request_model_has_spec_required_fields(
    pair: tuple[SpecOperation, ResourceMethod],
) -> None:
    spec_op, rm = pair
    model_cls = getattr(models_module, rm.request_model, None)
    assert model_cls is not None, (
        f"{rm.request_model!r} is not an exported model class"
    )

    field_names = {f.name for f in dataclasses.fields(model_cls)}
    required = spec_required_properties(spec_op.request_schema)

    missing = [name for name in required if name not in field_names]
    assert not missing, (
        f"{rm.request_model} has no field for spec-required propert"
        f"{'y' if len(missing) == 1 else 'ies'} of "
        f"{spec_op.group}/{spec_op.op_name}: {missing}"
    )


@pytest.mark.parametrize(
    "pair", REQUEST_CHECKS, ids=[_test_id(p) for p in REQUEST_CHECKS]
)
def test_request_model_required_fields_survive_dump(
    pair: tuple[SpecOperation, ResourceMethod], codec: object
) -> None:
    spec_op, rm = pair
    model_cls = getattr(models_module, rm.request_model, None)
    if model_cls is None:
        pytest.skip(f"{rm.request_model!r} is not an exported model class")

    field_names = {f.name for f in dataclasses.fields(model_cls)}
    required = [
        n
        for n in spec_required_properties(spec_op.request_schema)
        if n in field_names
    ]
    if not required:
        pytest.skip("no spec-required property maps to a field on this model")

    instance = build_model_instance(model_cls)
    dumped = codec.dump(instance)  # type: ignore[attr-defined]

    missing = [name for name in required if name not in dumped]
    assert not missing, (
        f"dumping {rm.request_model} drops spec-required "
        f"field(s) {missing} for "
        f"{spec_op.group}/{spec_op.op_name}"
    )
