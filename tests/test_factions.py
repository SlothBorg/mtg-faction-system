from mtg_faction_system import Color, Faction, create_factions, related


def test_create_factions_cycles_through_colors() -> None:
    factions = create_factions(7)
    assert [f.name for f in factions] == [f"Faction {i}" for i in range(7)]
    assert [f.color for f in factions] == [*Color, Color.WHITE, Color.BLUE]


def test_faction_is_not_its_own_ally() -> None:
    faction = Faction("Solo", Color.RED)
    assert not faction.is_ally_of(faction)


def test_same_color_factions_are_allies() -> None:
    a, b = Faction("A", Color.GREEN), Faction("B", Color.GREEN)
    assert a.is_ally_of(b)
    assert b.is_ally_of(a)


def test_related_filters_by_relation() -> None:
    factions = create_factions(6)  # Faction 0 and Faction 5 are both white
    white = factions[0]
    assert related(white, factions, Faction.is_ally_of) == [factions[5]]
    assert {f.color for f in related(white, factions, Faction.is_pal_of)} == {
        Color.BLUE,
        Color.GREEN,
    }
    assert {f.color for f in related(white, factions, Faction.is_rival_of)} == {
        Color.BLACK,
        Color.RED,
    }
