from collections.abc import Sequence

from .factions import Faction, create_factions, related
from .visualize import visualize


def prompt_for_count() -> int:
    while True:
        raw = input("How many factions to create? ")
        try:
            n = int(raw)
            if n > 0:
                return n
        except ValueError:
            pass
        print("Please enter a positive integer.")


def format_faction_list(entries: Sequence[Faction]) -> str:
    if not entries:
        return "none"
    return ", ".join(f"{e.name} ({e.color})" for e in entries)


def print_factions(factions_list: Sequence[Faction]) -> None:
    for faction in factions_list:
        header = f"| {faction.name} [{faction.color.upper()}] |"
        print("-" * len(header))
        print(header)
        print("-" * len(header))
        print(
            f"  Allies: {format_faction_list(related(faction, factions_list, Faction.is_ally_of))}"
        )
        print(
            f"  Rivals: {format_faction_list(related(faction, factions_list, Faction.is_rival_of))}"
        )
        print(
            f"  Pals:   {format_faction_list(related(faction, factions_list, Faction.is_pal_of))}"
        )


def main() -> None:
    faction_count = prompt_for_count()
    factions = create_factions(faction_count)

    print_factions(factions)

    print(f"Saved visualization to {visualize(factions)}")


if __name__ == "__main__":
    main()
