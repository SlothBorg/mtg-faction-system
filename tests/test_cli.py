from pathlib import Path

import pytest

from mtg_faction_system import cli, create_factions


def feed_input(monkeypatch: pytest.MonkeyPatch, *answers: str) -> None:
    """Make input() return each answer in turn."""
    replies = iter(answers)
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(replies))


def test_format_faction_list_empty() -> None:
    assert cli.format_faction_list([]) == "none"


def test_format_faction_list() -> None:
    factions = create_factions(2)
    assert cli.format_faction_list(factions) == "Faction 0 (white), Faction 1 (blue)"


def test_prompt_for_count_retries_until_positive_integer(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    feed_input(monkeypatch, "abc", "0", "-2", "3")
    assert cli.prompt_for_count() == 3
    assert capsys.readouterr().out.count("Please enter a positive integer.") == 3


def test_print_factions(capsys: pytest.CaptureFixture[str]) -> None:
    cli.print_factions(create_factions(2))
    assert capsys.readouterr().out.splitlines() == [
        "-" * 21,
        "| Faction 0 [WHITE] |",
        "-" * 21,
        "  Allies: none",
        "  Rivals: none",
        "  Pals:   Faction 1 (blue)",
        "-" * 20,
        "| Faction 1 [BLUE] |",
        "-" * 20,
        "  Allies: none",
        "  Rivals: none",
        "  Pals:   Faction 0 (white)",
    ]


def test_main_writes_png(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.chdir(tmp_path)
    feed_input(monkeypatch, "3")

    cli.main()

    output = tmp_path / "factions.png"
    assert output.read_bytes().startswith(b"\x89PNG")
    assert "Saved visualization to factions.png" in capsys.readouterr().out
