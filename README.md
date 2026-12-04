# MTG Faction System

A faction mapping tool inspired by the Monster Manual Sewn From Pants post [5 Point Star Faction System](https://monstermanualsewnfrompants.blogspot.com/2021/07/5-point-star-faction-system.html).

Give it a number of factions and it assigns each one a color from Magic: The Gathering's five-color wheel, works out which factions are allies, friendly or rivals.

Then draws the result as a digram, currently inspired by the back of an MTG card.

![Example diagram with seven factions](docs/example.png)

## How it works

The five colors sit on a wheel in the order printed on the back of an MTG card (see [`docs/card-back.jpg`](docs/card-back.jpg)):

```
White → Blue → Black → Red → Green → White
```

Every pair of factions has exactly one relationship, set by where their colors sit on the wheel:

| Relationship | Rule | Example (White) | In the diagram |
|---|---|---|---|
| **Allies** | Same color | Other White factions | Names are stacked |
| **Pals** | Neighbors on the wheel | Blue, Green | Solid purple line |
| **Rivals** | Opposite across the wheel | Black, Red | Dashed orange line |

Factions are given colors in wheel order. With more tthan five the colors repeat, repeated colors are allies.
Colors no faction holds are drawn faded, with no lines.

## Installation

Requires Python 3.13+ and [uv](https://docs.astral.sh/uv/).

```sh
git clone https://github.com/SlothBorg/mtg-faction-system.git
cd mtg-faction-system
uv sync
```

`uv sync` creates `.venv/` and installs the project along with the dev tools.

## Usage

```sh
uv run mtg-factions
# or
uv run python -m mtg_faction_system
```

You'll be prompted for a number (poitive integer) of factions to create.
The tool then prints each faction's relationships and saves the diagram as `factions.png` in the current directory.

### Example output

See [`docs/example.png`](`docs/example.png`)

```
How many factions to create? 6
---------------------
| Faction 0 [WHITE] |
---------------------
  Allies: Faction 5 (white)
  Rivals: Faction 2 (black), Faction 3 (red)
  Pals:   Faction 1 (blue), Faction 4 (green)
--------------------
| Faction 1 [BLUE] |
--------------------
  Allies: none
  Rivals: Faction 3 (red), Faction 4 (green)
  Pals:   Faction 0 (white), Faction 2 (black), Faction 5 (white)
...
Saved visualization to factions.png
```

## Layout

```
src/mtg_faction_system/
├── colors.py      # Color enum and the wheel rules (pals, rivals, allies)
├── factions.py    # Faction dataclass, create_factions(), related()
├── visualize.py   # draws the star diagram with matplotlib
├── cli.py         # interactive prompt and text output (mtg-factions command)
└── __main__.py    # python -m mtg_faction_system
tests/             # pytest suite
docs/              # card-back reference image and README example
```

## Development

```bash
uv run pytest              # run tests
uv run ruff check          # run linter
uv run ruff format         # run format check
uv run mypy src tests      # run type check (strict)
```

Dependencies are declared in `pyproject.toml` and pinned in `uv.lock`.
Add new ones with `uv add <package>`, or `uv add --dev <package>` for dev tools.
