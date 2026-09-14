"""Shared constants, enumerations and key bindings.

This module must not import any other project module, so that it can be
imported from anywhere without creating a cycle.
"""

from __future__ import annotations

from enum import Enum, auto
from typing import Final


class Tile(Enum):
    """A cell of the maze grid."""

    WALL = auto()
    CORRIDOR = auto()


class Direction(Enum):
    """A movement direction, stored as a (dx, dy) grid offset."""

    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)
    NONE = (0, 0)

    @property
    def dx(self) -> int:
        """Horizontal component of the direction."""
        return self.value[0]

    @property
    def dy(self) -> int:
        """Vertical component of the direction."""
        return self.value[1]

    def opposite(self) -> "Direction":
        """Return the direction pointing the other way."""
        return _OPPOSITES[self]


_OPPOSITES: Final[dict[Direction, Direction]] = {
    Direction.UP: Direction.DOWN,
    Direction.DOWN: Direction.UP,
    Direction.LEFT: Direction.RIGHT,
    Direction.RIGHT: Direction.LEFT,
    Direction.NONE: Direction.NONE,
}


class GameState(Enum):
    """Top level state of the application."""

    MAIN_MENU = auto()
    INSTRUCTIONS = auto()
    HIGHSCORES = auto()
    PLAYING = auto()
    PAUSED = auto()
    LEVEL_COMPLETE = auto()
    GAME_OVER = auto()
    VICTORY = auto()
    NAME_ENTRY = auto()
    QUIT = auto()


class GhostState(Enum):
    """Behavioural state of a ghost."""

    CHASE = auto()
    FRIGHTENED = auto()
    EATEN = auto()


# --- Highscore rules -------------------------------------------------
MAX_NAME_LENGTH: Final[int] = 10
MAX_HIGHSCORE_ENTRIES: Final[int] = 10

# --- Display ---------------------------------------------------------
WINDOW_WIDTH: Final[int] = 800
WINDOW_HEIGHT: Final[int] = 900
HUD_HEIGHT: Final[int] = 40
FPS: Final[int] = 60

# --- Colours (R, G, B) ----------------------------------------------
COLOR_BG: Final[tuple[int, int, int]] = (0, 0, 0)
COLOR_WALL: Final[tuple[int, int, int]] = (33, 33, 222)
COLOR_PACGUM: Final[tuple[int, int, int]] = (255, 255, 255)
COLOR_PLAYER: Final[tuple[int, int, int]] = (255, 255, 0)
COLOR_FRIGHTENED: Final[tuple[int, int, int]] = (33, 33, 222)
COLOR_TEXT: Final[tuple[int, int, int]] = (255, 255, 255)

GHOST_COLORS: Final[tuple[tuple[int, int, int], ...]] = (
    (255, 0, 0),      # Blinky
    (255, 184, 255),  # Pinky
    (0, 255, 255),    # Inky
    (255, 184, 82),   # Clyde
)
