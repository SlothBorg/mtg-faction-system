from dataclasses import dataclass

from colors import Color


@dataclass(frozen=True)
class Faction:
    name: str
    color: Color

    def is_ally_of(self, other):
        return other is not self and other.color == self.color

    def is_rival_of(self, other):
        return other.color in self.color.rivals

    def is_pal_of(self, other):
        return other.color in self.color.pals


def create_factions(n=5):
    colors = list(Color)
    return [
        Faction(name=f"Faction {i}", color=colors[i % len(colors)])
        for i in range(n)
    ]


def related(faction, factions_list, relation):
    """The factions in factions_list that `faction` has the given relation to."""
    return [other for other in factions_list if relation(faction, other)]
