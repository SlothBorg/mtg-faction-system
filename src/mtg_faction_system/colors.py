from __future__ import annotations

from enum import StrEnum, auto


class Color(StrEnum):
    """MTG's five colors, in back of the card order.
    Allies are the same color
    Pals are neighbors
    Rivals are opposites

    See docs/card-back.jpg
    """

    WHITE = auto()
    BLUE = auto()
    BLACK = auto()
    RED = auto()
    GREEN = auto()

    @property
    def wheel_position(self) -> int:
        return list(Color).index(self)

    def _step(self, offset: int) -> Color:
        wheel = list(Color)
        return wheel[(self.wheel_position + offset) % len(wheel)]

    @property
    def pals(self) -> tuple[Color, Color]:
        return self._step(-1), self._step(1)

    @property
    def rivals(self) -> tuple[Color, Color]:
        return self._step(2), self._step(-2)

    def is_ally_of(self, other: Color) -> bool:
        return other == self

    def is_pal_of(self, other: Color) -> bool:
        return other in self.pals

    def is_rival_of(self, other: Color) -> bool:
        return other in self.rivals
