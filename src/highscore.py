"""Persistent top-ten highscore table.

Stored as JSON on disk. Every read path is defensive: a missing file,
a corrupt file or malformed entries all degrade to an empty table
rather than raising.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Entry:
    """One highscore row."""

    name: str
    score: int


def validate_name(name: str) -> str:
    """Normalise a player name.

    Names are at most MAX_NAME_LENGTH characters and may contain only
    alphanumeric characters and spaces.

    Args:
        name: Raw name typed by the player.

    Returns:
        The cleaned name, never empty.
    """
    raise NotImplementedError


class HighscoreTable:
    """The top ten scores, loaded at start-up and saved at game end."""

    def __init__(self, path: str) -> None:
        """Create a table backed by the file at `path`."""
        self.path = path
        self.entries: list[Entry] = []

    def load(self) -> None:
        """Load entries from disk, tolerating any file error."""
        raise NotImplementedError

    def save(self) -> None:
        """Write entries to disk atomically."""
        raise NotImplementedError

    def add(self, name: str, score: int) -> None:
        """Insert a score and keep only the top ten.

        Args:
            name: Player name, validated before insertion.
            score: Non-negative score.
        """
        raise NotImplementedError

    def qualifies(self, score: int) -> bool:
        """Return True if `score` would enter the top ten."""
        raise NotImplementedError

    def top(self) -> list[Entry]:
        """Return the entries, highest score first."""
        raise NotImplementedError
