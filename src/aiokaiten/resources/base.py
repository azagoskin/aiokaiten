from __future__ import annotations

from typing import Any, TypeVar, cast

import httpx

from .._serialization import Codec
from .._transport import Transport

T = TypeVar("T")


class BaseResource:
    def __init__(self, transport: Transport, codec: Codec) -> None:
        self._transport = transport
        self._codec = codec

    def _load(self, model_cls: type[T], data: Any) -> T:
        return self._codec.load(model_cls, data)

    def _load_list(self, model_cls: type[T], data: Any) -> list[T]:
        return [self._codec.load(model_cls, item) for item in data]

    def _dump(self, obj: Any) -> dict[str, Any]:
        return self._codec.dump(obj)

    async def _get(
        self, path: str, *, params: dict[str, Any] | None = None
    ) -> Any:
        return await self._transport.request("GET", path, params=params)

    async def _post(
        self,
        path: str,
        *,
        json: Any | None = None,
        data: dict[str, Any] | None = None,
        files: dict[str, Any] | None = None,
    ) -> Any:
        return await self._transport.request(
            "POST", path, json=json, data=data, files=files
        )

    async def _put(
        self,
        path: str,
        *,
        json: Any | None = None,
        data: dict[str, Any] | None = None,
        files: dict[str, Any] | None = None,
    ) -> Any:
        return await self._transport.request(
            "PUT", path, json=json, data=data, files=files
        )

    async def _patch(self, path: str, *, json: Any | None = None) -> Any:
        return await self._transport.request("PATCH", path, json=json)

    async def _delete(
        self,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        json: Any | None = None,
    ) -> Any:
        return await self._transport.request(
            "DELETE", path, params=params, json=json
        )

    async def _raw(
        self,
        method: str,
        path: str,
        *,
        params: dict[str, Any] | None = None,
    ) -> httpx.Response:
        """Возвращает сырой ``httpx.Response`` без парсинга JSON.

        Нужен для эндпоинтов, отвечающих редиректом (например,
        скачивание файла по подписанной ссылке) — вызывающий код
        сам достаёт нужный заголовок (``Location`` и т.п.), так
        как тело ответа для таких эндпоинтов не JSON.
        """
        response = await self._transport.request(
            method, path, params=params, raw=True
        )
        return cast(httpx.Response, response)
