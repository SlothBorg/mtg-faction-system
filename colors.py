from enum import StrEnum, auto


class Color(StrEnum):
    """MTG's five colors, in back of the card order.
    Pals are neighbors
    Rivals are opposites

    See Magic_the_gathering-card_back.jpg
    """

    WHITE = auto()
    BLUE = auto()
    BLACK = auto()
    RED = auto()
    GREEN = auto()

    @property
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
