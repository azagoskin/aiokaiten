from __future__ import annotations

import sys

import pytest

from aiokaiten._serialization import get_codec
from aiokaiten._serialization.pydantic_backend import PydanticCodec


def test_get_codec_pydantic() -> None:
    assert isinstance(get_codec("pydantic"), PydanticCodec)


def test_get_codec_marshmallow() -> None:
    pytest.importorskip("marshmallow")
    from aiokaiten._serialization.marshmallow_backend import MarshmallowCodec

    assert isinstance(get_codec("marshmallow"), MarshmallowCodec)


def test_get_codec_unknown_backend_raises() -> None:
    with pytest.raises(ValueError, match="unknown backend"):
        get_codec("unknown")  # type: ignore[arg-type]


def test_marshmallow_backend_missing_raises_actionable_error(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.delitem(
        sys.modules,
        "aiokaiten._serialization.marshmallow_backend",
        raising=False,
    )
    monkeypatch.setitem(sys.modules, "marshmallow", None)
    monkeypatch.setitem(sys.modules, "marshmallow_dataclass", None)
    with pytest.raises(ImportError, match=r"aiokaiten\[marshmallow\]"):
        get_codec("marshmallow")
