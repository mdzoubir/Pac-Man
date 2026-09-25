"""Tests for the Entity class, on the fake maze."""

from src.constants import EAST, NORTH, SOUTH
from src.entities.entity import Entity
from src.grid import Grid
from tests.fake_maze import FAKE_MAZE

GRID = Grid(FAKE_MAZE)

# speed 4 = one step every 0.25 second
SPEED = 4.0
STEP = 0.25


def test_starts_stopped() -> None:
    """A new entity is on its cell and does not move."""
    e = Entity(2, 2, SPEED)
    assert (e.x, e.y, e.direction) == (2, 2, None)
    assert e.move(STEP, GRID) == []
    assert (e.x, e.y) == (2, 2)


def test_waits_before_step() -> None:
    """Before 1 / speed seconds, the entity does not move."""
    e = Entity(2, 2, SPEED)
    e.direction = EAST
    assert e.move(0.1, GRID) == []
    assert e.move(0.1, GRID) == []
    assert (e.x, e.y) == (2, 2)


def test_steps_when_time_is_up() -> None:
    """After 1 / speed seconds, the entity moves one cell."""
    e = Entity(2, 2, SPEED)
    e.direction = EAST
    e.move(0.1, GRID)
    e.move(0.1, GRID)
    assert e.move(0.1, GRID) == [(3, 2)]
    assert (e.x, e.y) == (3, 2)


def test_timer_restarts_after_step() -> None:
    """After a step, it waits again before the next one."""
    e = Entity(2, 2, SPEED)
    e.direction = EAST
    assert e.move(STEP, GRID) == [(3, 2)]
    assert e.move(0.1, GRID) == []
    assert e.move(0.2, GRID) == [(4, 2)]


def test_stops_at_wall() -> None:
    """The entity stays in the cell before a wall."""
    e = Entity(2, 2, SPEED)
    e.direction = EAST
    e.move(STEP, GRID)
    e.move(STEP, GRID)
    assert (e.x, e.y) == (4, 2)
    assert e.move(STEP, GRID) == []
    assert (e.x, e.y) == (4, 2)


def test_never_walks_into_wall() -> None:
    """A direction pointing at a wall does not move the entity."""
    e = Entity(0, 0, SPEED)
    e.direction = NORTH
    assert e.move(STEP, GRID) == []
    assert (e.x, e.y) == (0, 0)


def test_goes_down_a_corridor() -> None:
    """Going south from the top middle cell reaches the centre."""
    e = Entity(2, 0, SPEED)
    e.direction = SOUTH
    assert e.move(STEP, GRID) == [(2, 1)]
    assert e.move(STEP, GRID) == [(2, 2)]
