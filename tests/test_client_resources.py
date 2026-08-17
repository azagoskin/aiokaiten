from __future__ import annotations

import httpx
import pytest

from aiokaiten import AsyncKaiten
from aiokaiten._serialization import Backend
from aiokaiten.models import Card, CardCreate


def _handler(request: httpx.Request) -> httpx.Response:
    if request.method == "GET":
        return httpx.Response(
            200,
            json={
                "id": 1,
                "title": "hello",
                "board_id": 5,
                "tag_ids": [1, 2],
                "unexpected": "x",
            },
        )
    return httpx.Response(
        200, json={"id": 2, "title": "created", "board_id": 5}
    )


@pytest.mark.asyncio
async def test_cards_get_and_create_round_trip(backend: Backend) -> None:
    httpx_client = httpx.AsyncClient(
        base_url="https://x.kaiten.ru/api/v1",
        transport=httpx.MockTransport(_handler),
    )
    async with AsyncKaiten(
        domain="x", token="t", backend=backend, httpx_client=httpx_client
    ) as kaiten:
        card = await kaiten.cards.get(1)
        assert isinstance(card, Card)
        assert card.board_id == 5
        assert card.tag_ids == [1, 2]

        created = await kaiten.cards.create(CardCreate(title="new", board_id=5))
        assert created.id == 2
        assert created.title == "created"
