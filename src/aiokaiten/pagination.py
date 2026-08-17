from __future__ import annotations

from collections.abc import AsyncIterator, Awaitable, Callable
from typing import TypeVar

T = TypeVar("T")

DEFAULT_PAGE_SIZE = 100


async def paginate(
    fetch_page: Callable[[int, int], Awaitable[list[T]]],
    *,
    page_size: int = DEFAULT_PAGE_SIZE,
) -> AsyncIterator[T]:
    """Проходит по всем страницам эндпоинта со схемой пагинации
    ``offset``/``limit``.

    ``fetch_page(offset, limit)`` должна возвращать одну страницу
    элементов. Обход останавливается, как только страница
    оказывается короче ``page_size`` — это общепринятый признак
    последней страницы.
    """
    offset = 0
    while True:
        page = await fetch_page(offset, page_size)
        for item in page:
            yield item
        if len(page) < page_size:
            return
        offset += page_size
