from __future__ import annotations

import asyncio
import time


class RateLimiter:
    """Локальный токен-бакет лимитер частоты запросов.

    Держит частоту запросов, отправленных *этим* экземпляром
    клиента, не выше ``rate`` в секунду. Важно: лимит Kaiten (по
    умолчанию 50 req/s) общий для всех клиентов компании
    одновременно, а не персональный для каждого — поэтому даже при
    соблюдении локального лимита сервер может ответить 429 из-за
    нагрузки от других процессов/интеграций. Этот класс не
    пытается угадать состояние общего лимита (заголовки
    ``X-RateLimit-*`` в ответе отражают чужую нагрузку не меньше,
    чем нашу) — реакция на фактический 429 отдана
    :class:`aiokaiten._transport.Transport`, который повторяет
    запрос с минимальной паузой.
    """

    def __init__(self, rate: float = 50.0) -> None:
        self._interval = 1.0 / rate if rate > 0 else 0.0
        self._lock = asyncio.Lock()
        self._next_slot = 0.0

    async def acquire(self) -> None:
        async with self._lock:
            now = time.monotonic()
            wait_for = self._next_slot - now
            if wait_for > 0:
                await asyncio.sleep(wait_for)
                now = time.monotonic()
            self._next_slot = now + self._interval
