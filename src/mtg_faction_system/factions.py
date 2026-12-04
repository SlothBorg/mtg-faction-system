from __future__ import annotations

from collections.abc import Callable, Iterable
from dataclasses import dataclass

from .colors import Color


@dataclass(frozen=True)
class Faction:
    name: str
    color: Color

    def is_ally_of(self, other: Faction) -> bool:
        return other is not self and self.color.is_ally_of(other.color)

    def is_rival_of(self, other: Faction) -> bool:
        return self.color.is_rival_of(other.color)

    def is_pal_of(self, other: Faction) -> bool:
        return self.color.is_pal_of(other.color)


def create_factions(n: int = 5) -> list[Faction]:
    colors = list(Color)
    return [Faction(name=f"Faction {i}", color=colors[i % len(colors)]) for i in range(n)]


def related(
    faction: Faction,
    factions_list: Iterable[Faction],
    relation: Callable[[Faction, Faction], bool],
) -> list[Faction]:
    """The factions in factions_list that `faction` has the given relation to."""
    return [other for other in factions_list if relation(faction, other)]
