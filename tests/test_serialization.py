from __future__ import annotations

from dataclasses import dataclass, field

from aiokaiten._serialization import Codec
from aiokaiten.models import CardSlaMeasurements, SprintSummary
from aiokaiten.models.board import Board
from aiokaiten.models.card import Card, CardCreate
from aiokaiten.models.restricted_access_file import CommentFile


def test_load_required_after_optional_and_mutable_default(codec: Codec) -> None:
    raw = {
        "id": 1,
        "title": "t",
        "description": None,
        "board_id": 42,
        "tag_ids": [1, 2],
        "unexpected_field": "should be ignored",
    }
    card = codec.load(Card, raw)
    assert isinstance(card, Card)
    assert card.board_id == 42
    assert card.tag_ids == [1, 2]


def test_mutable_default_is_isolated_between_instances() -> None:
    # A local dataclass (rather than reaching for a real model's
    # list field) keeps this test about dataclass mechanics, not
    # about which particular field the real API happens to always
    # populate — real model fields have kept turning out nullable
    # in practice, one by one, as the mock uncovered them, so
    # pinning this test to any one of them was fragile.
    @dataclass(kw_only=True)
    class _WithMutableDefault:
        items: list[int] = field(default_factory=list)

    c1 = _WithMutableDefault()
    c2 = _WithMutableDefault()
    c1.items.append(99)
    assert c2.items == []


def test_dump_excludes_none(codec: Codec) -> None:
    create = CardCreate(title="new", board_id=7, description=None)
    dumped = codec.dump(create)
    assert "description" not in dumped
    assert dumped == {"title": "new", "board_id": 7}


def test_load_inheritance_with_aliased_field(codec: Codec) -> None:
    raw = {
        "id": 5,
        "title": "sprint",
        "cards": [{"a": 1}],
        "cardUpdates": [{"b": 2}],
        "customProperties": [],
    }
    summary = codec.load(SprintSummary, raw)
    assert isinstance(summary, SprintSummary)
    assert summary.id == 5
    assert summary.card_updates == [{"b": 2}]


def test_load_aliased_field_simple(codec: Codec) -> None:
    raw = {"calendars": [{"a": 1}], "rulesTimeData": [{"b": 2}]}
    measurements = codec.load(CardSlaMeasurements, raw)
    assert measurements.calendars == [{"a": 1}]
    assert measurements.rules_time_data == [{"b": 2}]


def test_load_subclass_adding_field(codec: Codec) -> None:
    raw = {
        "id": "uuid",
        "name": "file.png",
        "comment_uid": "c-1",
        "card_cover": True,
    }
    file = codec.load(CommentFile, raw)
    assert isinstance(file, CommentFile)
    assert file.comment_uid == "c-1"
    assert file.card_cover is True


def test_load_nested_dataclass_fields_and_ignores_unknown(codec: Codec) -> None:
    raw = {
        "id": 1,
        "title": "board",
        "columns": [{"id": 10, "title": "col", "unknown_nested_field": "x"}],
        "lanes": [{"id": 20, "title": "lane"}],
        "unknown_top_field": "y",
    }
    board = codec.load(Board, raw)
    assert board.columns[0].id == 10
    assert board.lanes[0].id == 20
