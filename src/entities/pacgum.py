"""Pacgums and super-pacgums."""

from __future__ import annotations

from src.level import Position


class PelletField:
    """All the pellets of a level.

    Pacgums fill most corridors; the four super-pacgums sit in the
    corners of the maze.
    """

    def __init__(self) -> None:
        """Create an empty pellet field."""
        self.pacgums: set[Position] = set()
        self.super_pacgums: set[Position] = set()

    def eat(self, pos: Position) -> int:
        """Consume the pellet at `pos`.

        Args:
            pos: Tile the player just entered.

        Returns:
            0 if there was no pellet, otherwise 1 for a pacgum and
            2 for a super-pacgum.
        """
        raise NotImplementedError

    def remaining(self) -> int:
        """Return how many pellets are left."""
        return len(self.pacgums) + len(self.super_pacgums)

    def clear(self) -> None:
        """Remove every pellet (used by the level-skip cheat)."""
        self.pacgums.clear()
        self.super_pacgums.clear()
