from __future__ import annotations

from typing import Literal

from .base import Codec

Backend = Literal["pydantic", "marshmallow"]


def get_codec(backend: Backend) -> Codec:
    if backend == "pydantic":
        from .pydantic_backend import PydanticCodec

        return PydanticCodec()
    if backend == "marshmallow":
        try:
            from .marshmallow_backend import MarshmallowCodec
        except ImportError as exc:
            raise ImportError(
                "backend='marshmallow' requires the marshmallow extra: "
                "pip install 'aiokaiten[marshmallow]'"
            ) from exc
        return MarshmallowCodec()
    raise ValueError(f"unknown backend: {backend!r}")


__all__ = ["Backend", "Codec", "get_codec"]
