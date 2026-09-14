"""Grid navigation tests."""

from __future__ import annotations

from src.constants import Tile
from src.level import Grid


def make_grid() -> Grid:
    """Build a tiny 3x3 grid with a single central corridor."""
    w, c = Tile.WALL, Tile.CORRIDOR
    return Grid([[w, w, w],
                 [w, c, w],
                 [w, w, w]])


def test_bounds() -> None:
    """Out-of-bounds coordinates count as walls, never as errors."""
    grid = make_grid()
    assert grid.is_wall(-1, 0)
    assert grid.is_wall(99, 99)
    assert not grid.is_wall(1, 1)
