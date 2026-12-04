from itertools import product

import pytest

from mtg_faction_system import Color


def test_wheel_order() -> None:
    assert list(Color) == [Color.WHITE, Color.BLUE, Color.BLACK, Color.RED, Color.GREEN]


@pytest.mark.parametrize(
    ("color", "pals", "rivals"),
    [
        (Color.WHITE, {Color.GREEN, Color.BLUE}, {Color.BLACK, Color.RED}),
        (Color.BLUE, {Color.WHITE, Color.BLACK}, {Color.RED, Color.GREEN}),
        (Color.BLACK, {Color.BLUE, Color.RED}, {Color.GREEN, Color.WHITE}),
        (Color.RED, {Color.BLACK, Color.GREEN}, {Color.WHITE, Color.BLUE}),
        (Color.GREEN, {Color.RED, Color.WHITE}, {Color.BLUE, Color.BLACK}),
    ],
)
def test_pals_and_rivals(color: Color, pals: set[Color], rivals: set[Color]) -> None:
    assert set(color.pals) == pals
    assert set(color.rivals) == rivals


@pytest.mark.parametrize(("a", "b"), list(product(Color, repeat=2)))
def test_relationships_are_symmetric(a: Color, b: Color) -> None:
    assert a.is_pal_of(b) == b.is_pal_of(a)
    assert a.is_rival_of(b) == b.is_rival_of(a)
    assert a.is_ally_of(b) == b.is_ally_of(a)


@pytest.mark.parametrize(("a", "b"), list(product(Color, repeat=2)))
def test_every_pair_has_exactly_one_relationship(a: Color, b: Color) -> None:
    relations = [a.is_ally_of(b), a.is_pal_of(b), a.is_rival_of(b)]
    assert relations.count(True) == 1
