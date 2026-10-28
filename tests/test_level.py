"""Tests for the Level class, on the fake maze."""

from src.constants import EAST, NORTH, WEST
from src.grid import Grid
from src.level import Level
from tests.fake_maze import FAKE_MAZE

CONFIG = {
    "points_per_pacgum": 10,
    "points_per_super_pacgum": 50,
    "points_per_ghost": 200,
    "pacgum": 42,
    "super_pacgum_duration": 7,
    "ghost_respawn_delay": 5,
}


def make_level() -> Level:
    """Build a new level on the fake maze."""
    return Level(Grid(FAKE_MAZE), CONFIG)


def test_items_placed() -> None:
    """Pacgums fill the open cells, super-pacgums the corners."""
    level = make_level()
    assert len(level.pacgums) == 16
    assert len(level.super_pacgums) == 4


def test_no_pacgum_on_special_cells() -> None:
    """No pacgum on closed cells, corners or the player start."""
    level = make_level()
    assert (1, 1) not in level.pacgums
    assert (0, 0) not in level.pacgums
    assert (2, 2) not in level.pacgums


def test_super_pacgums_in_corners() -> None:
    """The four super-pacgums are in the four corners."""
    level = make_level()
    assert level.super_pacgums == {(0, 0), (4, 0), (0, 4), (4, 4)}


def test_player_starts_in_centre() -> None:
    """The player starts in the middle cell."""
    level = make_level()
    assert level.player_start == (2, 2)


def test_eat_pacgum() -> None:
    """A pacgum gives its points once, then is gone."""
    level = make_level()
    assert level._eat((1, 0)) == 10
    assert level._eat((1, 0)) == 0
    assert (1, 0) not in level.pacgums


def test_eat_super_pacgum() -> None:
    """A super-pacgum gives its points once, then is gone."""
    level = make_level()
    assert level._eat((0, 0)) == 50
    assert level._eat((0, 0)) == 0
    assert (0, 0) not in level.super_pacgums


def test_eat_empty_cell() -> None:
    """An empty cell gives no points."""
    level = make_level()
    assert level._eat((2, 2)) == 0


def test_cleared() -> None:
    """The level is cleared only when everything is eaten."""
    level = make_level()
    assert not level.is_cleared()
    level.eat_all()
    assert level.is_cleared()


def test_cleared_needs_super_pacgums() -> None:
    """Eating only the small pacgums is not enough."""
    level = make_level()
    level.pacgums.clear()
    assert not level.is_cleared()


def test_set_direction() -> None:
    """The wanted direction is remembered."""
    level = make_level()
    level.set_direction(NORTH)
    assert level.player.wanted == NORTH


def test_nothing_happens_yet() -> None:
    """Before the ghosts and movement exist, nothing changes by itself."""
    level = make_level()
    assert level.update(0.1) == 0
    assert not level.player_caught()


def make_level_with(pacgum: int) -> Level:
    """Build a level on the fake maze with a given number of pacgums."""
    config = dict(CONFIG)
    config["pacgum"] = pacgum
    return Level(Grid(FAKE_MAZE), config)


def test_pacgum_count_from_config() -> None:
    """The config gives the number of pacgums."""
    assert len(make_level_with(10).pacgums) == 10
    assert len(make_level_with(1).pacgums) == 1


def test_pacgum_count_bigger_than_maze() -> None:
    """With more pacgums asked than free cells, every free cell has one."""
    assert len(make_level_with(1000).pacgums) == 16


def test_update_moves_and_eats() -> None:
    """After a key, update moves the player and returns the points."""
    level = make_level()
    level.set_direction(EAST)
    assert level.update(1.0) == 10
    assert (level.player.x, level.player.y) == (3, 2)
    assert (3, 2) not in level.pacgums


def test_update_super_pacgum() -> None:
    """Walking on a corner eats the super-pacgum."""
    level = make_level()
    level.ghosts.clear()  # isolate the pellet: no ghost on the corner to eat
    level.player.x, level.player.y = 1, 0
    level.set_direction(WEST)
    assert level.update(1.0) == 50
    assert (0, 0) not in level.super_pacgums
