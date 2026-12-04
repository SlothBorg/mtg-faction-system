A faction mapping tool inspired by Monster Manual Sewn From Pants post [5 Point Star Faction System ](https://monstermanualsewnfrompants.blogspot.com/2021/07/5-point-star-faction-system.html)


## Usage

```
uv sync                # create .venv and install the project + dev tools
uv run mtg-factions    # or: uv run python -m mtg_faction_system
```

Writes `factions.png` to the current directory.

## Development

```
uv run pytest
uv run ruff check
uv run mypy src tests
```
