from visualize import visualize

RIVALS = {
    'white': ['red', 'black'],
    'blue': ['red', 'green'],
    'black': ['green', 'white'],
    'red': ['white', 'blue'],
    'green': ['blue', 'black']
}
PALS = {
    'white': ['green', 'blue'],
    'blue': ['white', 'black'],
    'black': ['blue', 'red'],
    'red': ['black', 'green'],
    'green': ['red', 'white']
}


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
    colors = list(RIVALS)
    factions_return = []
    for i in range(n):
        factions_return.append({
            'name': f"Faction {i}",
            'color': colors[i % len(colors)],
        })

    return map_factions(factions_return)


def map_factions(factions_list):
    for faction in factions_list:
        rival_colors = get_faction_rivals(faction['color'])
        faction['allies'] = [
            {'name': other['name'], 'color': other['color']}
            for other in factions_list
            if other is not faction and other['color'] == faction['color']
        ]
        faction['rivals'] = [
            {'name': other['name'], 'color': other['color']}
            for other in factions_list
            if other['color'] in rival_colors
        ]
        pal_colors = get_faction_pals(faction['color'])
        faction['pals'] = [
            {'name': other['name'], 'color': other['color']}
            for other in factions_list
            if other['color'] in pal_colors
        ]

    return factions_list


def get_faction_rivals(color=''):
    return list(RIVALS.get(color, []))


def get_faction_pals(color=''):
    return list(PALS.get(color, []))


def format_faction_list(entries):
    if not entries:
        return "none"
    return ", ".join(f"{e['name']} ({e['color']})" for e in entries)


def print_factions(factions_list):
    for faction in factions_list:
        header = f"| {faction['name']} [{faction['color'].upper()}] |"
        print("-" * len(header))
        print(header)
        print("-" * len(header))
        print(f"  Allies: {format_faction_list(faction['allies'])}")
        print(f"  Rivals: {format_faction_list(faction['rivals'])}")
        print(f"  Pals:   {format_faction_list(faction['pals'])}")



if __name__ == "__main__":
    faction_count = prompt_for_count()
    factions = create_factions(faction_count)

    print_factions(factions)

    print(f"Saved visualization to {visualize(factions)}")