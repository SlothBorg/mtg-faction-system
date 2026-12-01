from enum import StrEnum, auto
from functools import cached_property


class Color(StrEnum):
    """MTG's five colors, in back of the card order.
    Allies are the same color
    Pals are neighbors
    Rivals are opposites

    See Magic_the_gathering-card_back.jpg
    """

    WHITE = auto()
    BLUE = auto()
    BLACK = auto()
    RED = auto()
    GREEN = auto()

    @cached_property
    def wheel_position(self):
        return list(Color).index(self)

    def _step(self, offset):
        wheel = list(Color)
        return wheel[(self.wheel_position + offset) % len(wheel)]

    @property
    def pals(self):
        return self._step(-1), self._step(1)

    @property
    def rivals(self):
        return self._step(2), self._step(-2)

    def is_ally_of(self, other):
        return other == self

    def is_pal_of(self, other):
        return other in self.pals

    def is_rival_of(self, other):
        return other in self.rivals
