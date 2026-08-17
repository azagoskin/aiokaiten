from __future__ import annotations

import asyncio
import time
from typing import Any

import httpx

from ._rate_limit import RateLimiter
from .exceptions import KaitenAPIError, exception_for_status

_RETRYABLE_SERVER_STATUS = {500, 502, 503, 504}

_RATE_LIMIT_RETRY_DELAY = 0.1
"""Пауза перед повтором запроса после 429.

Kaiten считает лимит запросов в секунду суммарно для всех клиентов
компании, а не для каждого по отдельности — поэтому дошедший до
нас 429 мог быть вызван чужой нагрузкой, и
``Retry-After``/``X-RateLimit-Reset`` в ответе отражают состояние
общего окна, а не именно нашего клиента (и часто сильно завышены
относительно момента, когда лимит реально освободится). Поэтому
вместо ожидания полного заявленного окна мы быстро повторяем
запрос с минимальной паузой, пока не получится или не кончатся
попытки.
"""


class Transport:
    """Низкоуровневый HTTP-слой, общий для всех ресурсов.

    Берёт на себя заголовки авторизации, ограничение частоты
    запросов, ретраи и маппинг ошибок — классам ресурсов
    остаётся только описать, *какой* эндпоинт вызвать.
    """

    def __init__(
        self,
        *,
        base_url: str,
        token: str,
        client: httpx.AsyncClient | None = None,
        timeout: float = 30.0,
        max_retries: int = 3,
        max_rate_limit_retries: int = 20,
        requests_per_second: float = 50.0,
        client_name: str | None = None,
        client_version: str | None = None,
    ) -> None:
        headers = {
            "Authorization": f"Bearer {token}",
            "Accept": "application/json",
        }
        if client_name:
            headers["X-kaiten-Client"] = client_name
        if client_version:
            headers["X-kaiten-Client-Version"] = client_version

        self._owns_client = client is None
        self._client = client or httpx.AsyncClient(
            base_url=base_url, headers=headers, timeout=timeout
        )
        if client is not None:
            self._client.headers.update(headers)

        self._max_retries = max_retries
        self._max_rate_limit_retries = max_rate_limit_retries
        self._rate_limiter = RateLimiter(requests_per_second)

    async def request(
        self,
        method: str,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        json: Any | None = None,
        data: dict[str, Any] | None = None,
        files: dict[str, Any] | None = None,
        raw: bool = False,
    ) -> Any:
        """Выполняет запрос с ретраями/рейт-лимитом.

        ``data``/``files`` — для ``multipart/form-data`` (загрузка
        файлов); ``httpx`` сам выставит нужный ``Content-Type`` с
        boundary, если передан ``files``.

        ``raw=True`` возвращает сырой :class:`httpx.Response`
        вместо распарсенного JSON — нужно для эндпоинтов, отдающих
        редирект (например, скачивание файла по подписанной
        ссылке) вместо тела ответа.
        """
        attempt = 0
        rate_limit_attempt = 0
        while True:
            await self._rate_limiter.acquire()
            response = await self._client.request(
                method, path, params=params, json=json, data=data, files=files
            )

            if response.status_code < 400:
                if raw:
                    return response
                if response.status_code == 204 or not response.content:
                    return None
                return response.json()

            if response.status_code == 429:
                rate_limit_attempt += 1
                if rate_limit_attempt > self._max_rate_limit_retries:
                    raise self._build_exception(
                        response, self._retry_after_seconds(response)
                    )
                await asyncio.sleep(_RATE_LIMIT_RETRY_DELAY)
                continue

            attempt += 1
            if (
                response.status_code in _RETRYABLE_SERVER_STATUS
                and attempt <= self._max_retries
            ):
                retry_after = self._retry_after_seconds(response)
                if retry_after is not None:
                    await asyncio.sleep(retry_after)
                else:
                    await asyncio.sleep(min(2 ** (attempt - 1), 30))
                continue

            raise self._build_exception(
                response, self._retry_after_seconds(response)
            )

    def _retry_after_seconds(self, response: httpx.Response) -> float | None:
        retry_after = response.headers.get("Retry-After")
        if retry_after is not None:
            try:
                return float(retry_after)
            except ValueError:
                pass
        reset = response.headers.get("X-RateLimit-Reset")
        if reset is not None:
            try:
                return max(0.0, float(reset) - time.time())
            except ValueError:
                pass
        return None

    def _build_exception(
        self, response: httpx.Response, retry_after: float | None
    ) -> KaitenAPIError:
        try:
            payload = response.json()
        except ValueError:
            payload = response.text
        return exception_for_status(response.status_code, payload, retry_after)

    async def aclose(self) -> None:
        if self._owns_client:
            await self._client.aclose()
