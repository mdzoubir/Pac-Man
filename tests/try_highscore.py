"""Run a manual persistence check without leaving generated score files.

Run from the project root: python -m tests.try_highscore
"""

from pathlib import Path
from tempfile import TemporaryDirectory

from src.highscore import HighscoreTable


def main() -> None:
    """Exercise sorting, persistence, top-ten limits and invalid scores."""
    with TemporaryDirectory() as directory:
        path = str(Path(directory) / "scores.json")
        table = HighscoreTable(path)
        table.add("AIMAN", 500)
        table.add("ZOUBIR", 900)
        table.add("PLAYER", 200)
        assert table.entries()[0] == ("ZOUBIR", 900)
        table.save()
        loaded = HighscoreTable(path)
        loaded.load()
        assert loaded.entries() == table.entries()
        for number in range(15):
            table.add(f"P{number}", number * 100)
        assert len(table.entries()) == 10
        try:
            table.add("AIMAN", -1)
        except ValueError:
            pass
        else:
            raise AssertionError("A negative score was accepted")
        print("Highscore sorting, persistence and validation checks passed.")


if __name__ == "__main__":
    main()
