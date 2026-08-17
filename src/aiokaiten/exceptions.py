from __future__ import annotations

from typing import Any


class KaitenError(Exception):
    """Базовый класс для всех ошибок aiokaiten."""


class KaitenAPIError(KaitenError):
    """Поднимается, когда Kaiten API отвечает не-2xx статус-кодом."""

    def __init__(
        self, status_code: int, payload: Any, message: str | None = None
    ) -> None:
        self.status_code = status_code
        self.payload = payload
        super().__init__(
            message or f"Kaiten API error {status_code}: {payload!r}"
        )


class KaitenAuthError(KaitenAPIError):
    """401/403 — токен неверный/отсутствует, либо не хватает прав."""


class KaitenNotFoundError(KaitenAPIError):
    """404 — ресурс не найден."""


class KaitenValidationError(KaitenAPIError):
    """422 — тело запроса отклонено API."""


class KaitenRateLimitError(KaitenAPIError):
    """429 — превышен лимит запросов."""

    def __init__(
        self,
        status_code: int,
        payload: Any,
        retry_after: float | None,
        message: str | None = None,
    ) -> None:
        self.retry_after = retry_after
        super().__init__(status_code, payload, message)


class KaitenServerError(KaitenAPIError):
    """5xx — ошибка на стороне сервера."""


_STATUS_TO_EXCEPTION: dict[int, type[KaitenAPIError]] = {
    401: KaitenAuthError,
    403: KaitenAuthError,
    404: KaitenNotFoundError,
    422: KaitenValidationError,
    429: KaitenRateLimitError,
}


def exception_for_status(
    status_code: int, payload: Any, retry_after: float | None = None
) -> KaitenAPIError:
    if status_code == 429:
        return KaitenRateLimitError(status_code, payload, retry_after)
    exc_cls = _STATUS_TO_EXCEPTION.get(status_code)
    if exc_cls is None:
        exc_cls = KaitenServerError if status_code >= 500 else KaitenAPIError
    return exc_cls(status_code, payload)
