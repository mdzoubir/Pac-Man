"""Maze grid and level construction.

A Level bundles a Grid with the initial placement of the player, the
ghosts, the pacgums and the super-pacgums, plus the level timer.
"""

from __future__ import annotations

from src.config_loader import Config
from src.constants import Tile


Position = tuple[int, int]


class Grid:
    """A 2D maze grid of walls and corridors.

    All accessors are bounds-checked and never raise IndexError.
    """

    def __init__(self, tiles: list[list[Tile]]) -> None:
        """Build a grid from a rectangular list of tile rows."""
        self._tiles = tiles
        self.height = len(tiles)
        self.width = len(tiles[0]) if tiles else 0

    def in_bounds(self, x: int, y: int) -> bool:
        """Return True if (x, y) lies inside the grid."""
        return 0 <= x < self.width and 0 <= y < self.height

    def is_wall(self, x: int, y: int) -> bool:
        """Return True if (x, y) is a wall or outside the grid."""
        if not self.in_bounds(x, y):
            return True
        return self._tiles[y][x] is Tile.WALL

    def neighbors(self, x: int, y: int) -> list[Position]:
        """Return the walkable tiles orthogonally adjacent to (x, y)."""
        raise NotImplementedError

    def center(self) -> Position:
        """Return the corridor closest to the centre of the maze."""
        raise NotImplementedError

    def corners(self) -> list[Position]:
        """Return the corridor closest to each of the four corners."""
        raise NotImplementedError


class Level:
    """One playable level: a maze plus everything placed inside it."""

    def __init__(self, grid: Grid, config: Config, index: int) -> None:
        """Build a level.

        Args:
            grid: The maze for this level.
            config: Validated game configuration.
            index: Zero-based level number.
        """
        self.grid = grid
        self.config = config
        self.index = index
        self.time_left: float = float(config.level_max_time)

    def place_pellets(self) -> None:
        """Place pacgums in the corridors and super-pacgums in corners."""
        raise NotImplementedError

    def player_spawn(self) -> Position:
        """Return the player's starting position (maze centre)."""
        raise NotImplementedError

    def ghost_spawns(self) -> list[Position]:
        """Return the four ghost starting positions (one per corner)."""
        raise NotImplementedError

    def is_complete(self) -> bool:
        """Return True when every pacgum has been eaten."""
        raise NotImplementedError


def build_level(config: Config, index: int) -> Level:
    """Create level `index`.

    Level 0 uses the configured seed; later levels are random.

    Args:
        config: Validated game configuration.
        index: Zero-based level number.

    Returns:
        A ready-to-play Level.
    """
    raise NotImplementedError
