"""Минимальный пример использования. Требует переменные окружения KAITEN_DOMAIN и KAITEN_TOKEN."""

from __future__ import annotations

import asyncio
import os

from aiokaiten import AsyncKaiten
from aiokaiten.models import (
    CardChecklistCreate,
    CardChecklistItemCreate,
    CardCommentCreate,
    CardTagCreate,
)


async def main() -> None:
    domain = os.environ["KAITEN_DOMAIN"]
    token = os.environ["KAITEN_TOKEN"]

    async with AsyncKaiten(domain=domain, token=token) as kaiten:
        me = await kaiten.users.me()
        print(f"Authenticated as {me.full_name} ({me.email})")

        spaces = await kaiten.spaces.list()
        for space in spaces:
            print(f"space: {space.id} {space.title}")

        first_space = spaces[0] if spaces else None
        if first_space is None:
            return

        boards = await kaiten.boards.list_for_space(first_space.id)
        for board in boards:
            print(f"  board: {board.id} {board.title}")

        first_card = None
        async for card in kaiten.cards.iter_all(space_id=first_space.id):
            print(f"card: {card.id} {card.title}")
            first_card = first_card or card

        if first_card is None:
            return

        # Работа с карточкой: комментарии, теги, участники, чек-листы — всё через
        # плоский список ресурсов на kaiten.*, без вложенности.
        comment = await kaiten.card_comments.add(
            first_card.id, CardCommentCreate(text="Комментарий из aiokaiten")
        )
        print(f"added comment: {comment.id}")

        tag = await kaiten.card_tags.add(first_card.id, CardTagCreate(name="aiokaiten"))
        print(f"added tag: {tag.name}")

        await kaiten.card_members.add(first_card.id, user_id=me.id)
        members = await kaiten.card_members.list(first_card.id)
        print(f"card members: {[m.id for m in members]}")

        checklist = await kaiten.card_checklists.add(
            first_card.id, CardChecklistCreate(name="Чек-лист из примера")
        )
        await kaiten.card_checklist_items.add(
            first_card.id, checklist.id, CardChecklistItemCreate(text="Первый пункт")
        )
        print(f"added checklist: {checklist.id}")


if __name__ == "__main__":
    asyncio.run(main())
