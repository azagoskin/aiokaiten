from __future__ import annotations

import pytest

from aiokaiten._serialization import Backend, Codec, get_codec


@pytest.fixture(params=["pydantic", "marshmallow"])
def backend(request: pytest.FixtureRequest) -> Backend:
    name: Backend = request.param
    pytest.importorskip(name)
    return name


@pytest.fixture
def codec(backend: Backend) -> Codec:
    return get_codec(backend)
