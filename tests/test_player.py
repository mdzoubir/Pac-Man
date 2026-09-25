"""Tests for the Player class, on the fake maze."""

from src.constants import EAST, NORTH, SOUTH
from src.entities.player import Player
from src.grid import Grid
from tests.fake_maze import FAKE_MAZE

GRID = Grid(FAKE_MAZE)

# speed 4 = one step every 0.25 second
SPEED = 4.0
STEP = 0.25


def test_no_key_no_move() -> None:
    """Without a key pressed, Pac-Man stays on his cell."""
    p = Player(2, 2, SPEED)
    assert p.move(STEP, GRID) == []
    assert (p.x, p.y) == (2, 2)


def test_one_press_one_cell() -> None:
    """One key press moves Pac-Man one cell, then he stops."""
    p = Player(2, 2, SPEED)
    p.wanted = EAST
    assert p.move(STEP, GRID) == [(3, 2)]
    assert p.move(STEP, GRID) == []
    assert (p.x, p.y) == (3, 2)


def test_two_presses_two_cells() -> None:
    """Each key press is one more cell."""
    p = Player(2, 2, SPEED)
    p.wanted = EAST
    p.move(STEP, GRID)
    p.wanted = EAST
    assert p.move(STEP, GRID) == [(4, 2)]


def test_press_into_wall_does_nothing() -> None:
    """A press towards a wall is ignored and forgotten."""
    p = Player(3, 2, SPEED)
    p.wanted = NORTH            # (3, 2) has a wall on the north
    assert p.move(STEP, GRID) == []
    assert p.wanted is None
    assert p.move(STEP, GRID) == []
    assert (p.x, p.y) == (3, 2)


def test_change_direction() -> None:
    """Each press can go in a different direction."""
    p = Player(2, 2, SPEED)
    p.wanted = SOUTH
    assert p.move(STEP, GRID) == [(2, 3)]
    p.wanted = NORTH
    assert p.move(STEP, GRID) == [(2, 2)]


def test_border_wall() -> None:
    """Pac-Man cannot leave the maze."""
    p = Player(4, 2, SPEED)
    p.wanted = EAST             # (4, 2) has a wall on the east
    assert p.move(STEP, GRID) == []
    assert (p.x, p.y) == (4, 2)
