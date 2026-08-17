"""Grounds the client against the real Kaiten API spec at
``tests/consts/kaiten_api.json`` (sourced from
https://developers.kaiten.ru/).

For every operation the spec and the implementation agree exists
(see ``spec_support.match_operations``), each test:
  1. calls the resource method with synthetic arguments and
     asserts the request actually sent has the HTTP method and
     path the spec documents (path params substituted
     positionally, so a param-order bug would surface here too),
     and
  2. if the spec documents response fields, asserts every one of
     them is present (and, for simple scalar types, equal to the
     synthetic value fed back) on the parsed model.

These tests intentionally do not touch library code — a failure
here means the implementation diverges from the documented API,
which is exactly what should surface.
"""

from __future__ import annotations

import dataclasses
import re
from typing import Any

import httpx
import pytest
from spec_support import (
    RESOURCE_ATTR,
    ResourceMethod,
    SpecOperation,
    build_model_instance,
    build_response_json,
    match_operations,
    resolve_attr,
    sample_for_py_type,
    sample_for_spec_type,
)

from aiokaiten import AsyncKaiten
from aiokaiten import models as models_module
from aiokaiten._serialization import Backend

MATCHED = match_operations().matched


def _test_id(pair: tuple[SpecOperation, ResourceMethod]) -> str:
    op, rm = pair
    return f"{op.group}::{op.op_name}::{rm.method}"


def _build_call_kwargs(
    rm: ResourceMethod,
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Returns (kwargs to call the method with,
    {path_param_name: value})."""
    kwargs: dict[str, Any] = {}
    path_values: dict[str, Any] = {}

    request_param_name = None
    if rm.request_model:
        for p in rm.params:
            if p.annotation == rm.request_model:
                request_param_name = p.name
                break

    for p in rm.params:
        if p.name == request_param_name:
            model_cls = getattr(models_module, rm.request_model, None)
            kwargs[p.name] = (
                build_model_instance(model_cls) if model_cls else None
            )
            continue
        is_path_param = p.name in rm.path_param_names
        if not p.required and not is_path_param:
            continue
        value = sample_for_py_type(p.annotation)
        kwargs[p.name] = value
        if is_path_param:
            path_values[p.name] = value

    return kwargs, path_values


def _expected_path(
    spec_op: SpecOperation, rm: ResourceMethod, path_values: dict[str, Any]
) -> str:
    ordered_values = [path_values[name] for name in rm.path_param_names]
    path = spec_op.path
    for value in ordered_values:
        path = re.sub(r"\{[^}]+\}", str(value), path, count=1)
    return "/api/v1" + path


@pytest.mark.asyncio
@pytest.mark.parametrize("pair", MATCHED, ids=[_test_id(p) for p in MATCHED])
async def test_request_routing_matches_spec(
    backend: Backend, pair: tuple[SpecOperation, ResourceMethod]
) -> None:
    spec_op, rm = pair
    kwargs, path_values = _build_call_kwargs(rm)

    if len(path_values) != len(rm.path_param_names):
        pytest.fail(
            f"could not resolve a value for every path param in {rm.path!r} "
            f"(have {sorted(path_values)}, need {rm.path_param_names})"
        )

    captured: dict[str, Any] = {}

    def handler(request: httpx.Request) -> httpx.Response:
        captured["method"] = request.method
        captured["path"] = request.url.path
        response_body = (
            build_response_json(spec_op.response_body)
            if spec_op.response_body
            else {}
        )
        body = [response_body] if rm.is_list else response_body
        return httpx.Response(
            200, json=body, headers={"Location": "https://example.com/x"}
        )

    httpx_client = httpx.AsyncClient(
        base_url="https://spec-test.kaiten.ru/api/v1",
        transport=httpx.MockTransport(handler),
    )
    async with AsyncKaiten(
        domain="spec-test",
        token="t",
        backend=backend,
        httpx_client=httpx_client,
    ) as kaiten:
        resource = resolve_attr(kaiten, RESOURCE_ATTR[rm.class_name])
        method = getattr(resource, rm.method)
        try:
            await method(**kwargs)
        except Exception:
            # response-shape issues are covered by
            # test_response_fields_match_spec
            pass

    assert captured.get("method") == spec_op.verb, (
        f"{rm.class_name}.{rm.method} sent {captured.get('method')}, "
        f"spec documents {spec_op.verb} {spec_op.path}"
    )
    assert captured.get("path") == _expected_path(spec_op, rm, path_values), (
        f"{rm.class_name}.{rm.method} requested {captured.get('path')}, "
        f"spec documents {spec_op.verb} {spec_op.path}"
    )


def _build_model_aware_response_json(
    spec_op: SpecOperation, model_cls: type
) -> dict[str, Any]:
    """Builds the mocked response body for
    ``test_response_fields_match_spec``.

    For a field that already exists on ``model_cls``, samples a
    value from *our* field's own type annotation rather than the
    spec's type label. The spec occasionally disagrees with itself
    about a field's type across different operations/groups (e.g.
    an id typed "integer" in one place and "string" in another) -
    trusting our own (already-verified) field type avoids failing
    on that spec inconsistency while still exercising the field.
    Genuinely new/undeclared fields fall back to the spec-derived
    type, matching what the "missing fields" assertion below is
    checking for.
    """
    model_fields = {f.name: f for f in dataclasses.fields(model_cls)}
    alias_to_field = {
        f.metadata["data_key"]: f.name
        for f in dataclasses.fields(model_cls)
        if "data_key" in f.metadata
    }

    body: dict[str, Any] = {}
    for f in spec_op.response_body or ():
        name = f.get("name")
        if not name:
            continue
        model_field = model_fields.get(alias_to_field.get(name, name))
        if model_field is not None:
            ann = (
                model_field.type
                if isinstance(model_field.type, str)
                else str(model_field.type)
            )
            body[name] = sample_for_py_type(ann)
        else:
            body[name] = sample_for_spec_type(
                f.get("type"), name, f.get("description", "")
            )
    return body


RESPONSE_CHECKS = [
    p for p in MATCHED if p[0].response_body and not p[1].returns_none
]


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "pair", RESPONSE_CHECKS, ids=[_test_id(p) for p in RESPONSE_CHECKS]
)
async def test_response_fields_match_spec(
    backend: Backend, pair: tuple[SpecOperation, ResourceMethod]
) -> None:
    spec_op, rm = pair
    model_cls = (
        getattr(models_module, rm.response_model, None)
        if rm.response_model
        else None
    )
    if model_cls is None:
        pytest.skip(
            f"{rm.response_model!r} is not a model class "
            f"(e.g. a raw str/None return)"
        )

    kwargs, _ = _build_call_kwargs(rm)
    response_json = _build_model_aware_response_json(spec_op, model_cls)
    body = [response_json] if rm.is_list else response_json

    def handler(_request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json=body)

    httpx_client = httpx.AsyncClient(
        base_url="https://spec-test.kaiten.ru/api/v1",
        transport=httpx.MockTransport(handler),
    )
    async with AsyncKaiten(
        domain="spec-test",
        token="t",
        backend=backend,
        httpx_client=httpx_client,
    ) as kaiten:
        resource = resolve_attr(kaiten, RESOURCE_ATTR[rm.class_name])
        method = getattr(resource, rm.method)
        try:
            result = await method(**kwargs)
        except Exception as exc:  # noqa: BLE001
            pytest.fail(
                f"{rm.response_model} failed to parse a "
                f"spec-shaped response for "
                f"{spec_op.group}/{spec_op.op_name}: {exc!r}"
            )

    obj = result[0] if rm.is_list else result

    # Field names aliased via field(metadata={"data_key": ...})
    # expose a different Python attribute name than the API's
    # JSON key - resolve those before declaring "missing".
    alias_to_field = {
        f.metadata["data_key"]: f.name
        for f in dataclasses.fields(obj)
        if "data_key" in f.metadata
    }

    missing: list[str] = []
    mismatched: list[str] = []
    for f in spec_op.response_body:
        name = f.get("name")
        if not name or not name.isidentifier():
            continue
        # The value actually placed in the mocked response for
        # this field - see _build_model_aware_response_json.
        # Comparing against this (rather than recomputing a
        # sample independently) keeps "what we sent" and "what
        # we expect back" from drifting apart, and containers
        # are skipped as uninformative.
        expected = response_json.get(name)
        try:
            actual = getattr(obj, alias_to_field.get(name, name))
        except AttributeError:
            missing.append(name)
            continue
        if isinstance(expected, (list, dict)) or expected is None:
            continue
        if actual != expected:
            mismatched.append(f"{name} (expected {expected!r}, got {actual!r})")

    assert not missing, (
        f"{rm.response_model} is missing fields documented in spec for "
        f"{spec_op.group}/{spec_op.op_name}: {missing}"
    )
    assert not mismatched, (
        f"{rm.response_model} fields don't round-trip for "
        f"{spec_op.group}/{spec_op.op_name}: {mismatched}"
    )
