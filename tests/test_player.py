"""Tests for the Player class, on the fake maze."""

from src.constants import EAST, NORTH, WEST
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


def test_starts_with_key() -> None:
    """A key pressed while stopped makes Pac-Man start."""
    p = Player(2, 2, SPEED)
    p.wanted = EAST
    assert p.move(STEP, GRID) == [(3, 2)]


def test_turn_blocked_keeps_straight() -> None:
    """If the wanted side has a wall, Pac-Man keeps going straight."""
    p = Player(2, 2, SPEED)
    p.wanted = EAST
    p.move(STEP, GRID)
    p.wanted = NORTH            # (3, 2) has a wall on the north
    assert p.move(STEP, GRID) == [(4, 2)]
    assert p.direction == EAST


def test_buffered_turn() -> None:
    """A turn pressed early happens at the first cell where it is open."""
    p = Player(2, 2, SPEED)
    p.wanted = EAST
    p.move(STEP, GRID)
    p.wanted = NORTH
    p.move(STEP, GRID)          # (3, 2) -> (4, 2), north still closed
    assert p.move(STEP, GRID) == [(4, 1)]
    assert p.direction == NORTH


def test_u_turn() -> None:
    """Pac-Man can turn back at any time."""
    p = Player(2, 2, SPEED)
    p.wanted = EAST
    p.move(STEP, GRID)
    p.wanted = WEST
    assert p.move(STEP, GRID) == [(2, 2)]


def test_stops_at_wall() -> None:
    """With a wall ahead and no open wanted side, Pac-Man stays."""
    p = Player(4, 2, SPEED)
    p.wanted = EAST             # (4, 2) has a wall on the east
    assert p.move(STEP, GRID) == []
    assert (p.x, p.y) == (4, 2)
