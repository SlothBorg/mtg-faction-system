from dataclasses import dataclass

from colors import Color
from visualize import visualize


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


def prompt_for_count():
    while True:
        raw = input("How many factions to create? ")
        try:
            n = int(raw)
            if n > 0:
                return n
        except ValueError:
            pass
        print("Please enter a positive integer.")


def create_factions(n=5):
    colors = list(Color)
    return [
        Faction(name=f"Faction {i}", color=colors[i % len(colors)])
        for i in range(n)
    ]


def related(faction, factions_list, relation):
    """The factions in factions_list that `faction` has the given relation to."""
    return [other for other in factions_list if relation(faction, other)]


def format_faction_list(entries):
    if not entries:
        return "none"
    return ", ".join(f"{e.name} ({e.color})" for e in entries)


def print_factions(factions_list):
    for faction in factions_list:
        header = f"| {faction.name} [{faction.color.upper()}] |"
        print("-" * len(header))
        print(header)
        print("-" * len(header))
        print(f"  Allies: {format_faction_list(related(faction, factions_list, Faction.is_ally_of))}")
        print(f"  Rivals: {format_faction_list(related(faction, factions_list, Faction.is_rival_of))}")
        print(f"  Pals:   {format_faction_list(related(faction, factions_list, Faction.is_pal_of))}")


if __name__ == "__main__":
    faction_count = prompt_for_count()
    factions = create_factions(faction_count)

    print_factions(factions)

    print(f"Saved visualization to {visualize(factions)}")
