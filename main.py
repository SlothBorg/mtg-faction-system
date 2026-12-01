from dataclasses import dataclass, field

from colors import Color
from visualize import visualize


@dataclass(eq=False)
class Faction:
    name: str
    color: Color
    allies: list['Faction'] = field(default_factory=list, repr=False)
    rivals: list['Faction'] = field(default_factory=list, repr=False)
    pals: list['Faction'] = field(default_factory=list, repr=False)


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
    factions_return = [
        Faction(name=f"Faction {i}", color=colors[i % len(colors)])
        for i in range(n)
    ]

    return map_factions(factions_return)


def map_factions(factions_list):
    for faction in factions_list:
        faction.allies = [
            other for other in factions_list
            if other is not faction and other.color == faction.color
        ]
        faction.rivals = [
            other for other in factions_list
            if other.color in faction.color.rivals
        ]
        faction.pals = [
            other for other in factions_list
            if other.color in faction.color.pals
        ]

    return factions_list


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
        print(f"  Allies: {format_faction_list(faction.allies)}")
        print(f"  Rivals: {format_faction_list(faction.rivals)}")
        print(f"  Pals:   {format_faction_list(faction.pals)}")


if __name__ == "__main__":
    faction_count = prompt_for_count()
    factions = create_factions(faction_count)

    print_factions(factions)

    print(f"Saved visualization to {visualize(factions)}")
