"""Adapter around the assigned external A-Maze-ing package.

The external package is used as-is and is never modified. This module
is the only place in the project that knows about its interface: it
translates the generated maze into the project's own Grid type.
"""

from __future__ import annotations

from src.level import Grid


class MazeGenerationError(Exception):
    """Raised when the external generator cannot produce a valid maze."""


def generate_maze(width: int, height: int, seed: int | None = None) -> Grid:
    """Generate a maze using the assigned A-Maze-ing package.

    PERFECT is always set to False: a perfect maze has no loops and is
    unplayable as a Pac-Man level.

    Args:
        width: Maze width in tiles.
        height: Maze height in tiles.
        seed: Seed for reproducible generation, or None for random.

    Returns:
        The generated maze converted to the project's Grid type.

    Raises:
        MazeGenerationError: If the external package fails or returns
            something that is not a usable maze.
    """
    raise NotImplementedError


def validate_maze(grid: Grid) -> bool:
    """Check that a generated maze is playable.

    A playable maze has corridors, a reachable centre, and four
    reachable corners.

    Args:
        grid: The maze to check.

    Returns:
        True if the maze can be used as a level.
    """
    raise NotImplementedError
