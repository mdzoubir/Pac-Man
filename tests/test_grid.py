"""Tests for the Grid class, on the fake maze."""

from src.constants import NORTH, EAST, SOUTH, WEST
from src.grid import Grid
from tests.fake_maze import FAKE_MAZE, REAL_MAZE


def test_size() -> None:
    """The grid knows its width and height."""
    grid = Grid(FAKE_MAZE)
    assert grid.width == 5
    assert grid.height == 5


def test_walls() -> None:
    """Walls are read from the bits of each cell."""
    grid = Grid(FAKE_MAZE)
    assert grid.has_wall(0, 0, NORTH)
    assert grid.has_wall(0, 0, WEST)
    assert not grid.has_wall(0, 0, EAST)
    assert not grid.has_wall(0, 0, SOUTH)


def test_outside_is_wall() -> None:
    """A cell outside the maze has walls everywhere."""
    grid = Grid(FAKE_MAZE)
    assert grid.has_wall(-1, 0, EAST)
    assert grid.has_wall(5, 0, WEST)


def test_closed() -> None:
    """Cells with all four walls are closed."""
    grid = Grid(FAKE_MAZE)
    assert grid.is_closed(1, 1)
    assert not grid.is_closed(2, 2)


def test_neighbours() -> None:
    """Neighbours are the cells reachable in one step."""
    grid = Grid(FAKE_MAZE)
    assert sorted(grid.neighbours(2, 2)) == [(1, 2), (2, 1), (2, 3), (3, 2)]
    assert sorted(grid.neighbours(0, 0)) == [(0, 1), (1, 0)]


def test_center() -> None:
    """The centre is the middle cell."""
    grid = Grid(FAKE_MAZE)
    assert grid.center() == (2, 2)


def test_corners() -> None:
    """The corners are in this order: top left, top right, bottom left,
    bottom right."""
    grid = Grid(FAKE_MAZE)
    assert grid.corners() == [(0, 0), (4, 0), (0, 4), (4, 4)]


def test_real_maze_walls_agree() -> None:
    """In the realistic maze, two neighbours always agree on their wall."""
    grid = Grid(REAL_MAZE)
    for y in range(grid.height):
        for x in range(grid.width):
            if x + 1 < grid.width:
                assert grid.has_wall(x, y, EAST) == grid.has_wall(
                    x + 1, y, WEST)
            if y + 1 < grid.height:
                assert grid.has_wall(x, y, SOUTH) == grid.has_wall(
                    x, y + 1, NORTH)


def test_real_maze_corners_and_centre_open() -> None:
    """The corners and the centre are not closed cells."""
    grid = Grid(REAL_MAZE)
    for (x, y) in grid.corners() + [grid.center()]:
        assert not grid.is_closed(x, y)
