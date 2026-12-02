"""Values shared by the whole game.

Types, colours, directions, keys and speeds are all here, so they are
changed in one place. Colours are (red, green, blue).
"""

from pathlib import Path
import sys
from typing import Dict, Tuple

Position = Tuple[int, int]
Color = Tuple[int, int, int]

BACKGROUND_COLOR: Color = (155, 188, 15)
WALL_COLOR: Color = (15, 56, 15)

# Directions. Each one is also the wall bit of A-Maze-ing for that side:
# 1 = North, 2 = East, 4 = South, 8 = West.
NORTH = 1
EAST = 2
SOUTH = 4
WEST = 8

# How x and y change when moving one cell in each direction.
MOVES: Dict[int, Tuple[int, int]] = {
    NORTH: (0, -1),
    EAST: (1, 0),
    SOUTH: (0, 1),
    WEST: (-1, 0)
}

# The reverse of MOVES: an offset (dx, dy) between two touching cells ->
# the direction that goes that way.
OFFSET_TO_DIRECTION: Dict[Position, int] = {
    (0, -1): 1,
    (1, 0): 2,
    (0, 1): 4,
    (-1, 0): 8,
}

# Key name (from Renderer.get_keys) -> direction.
KEY_TO_DIRECTION: Dict[str, int] = {
    "up": NORTH,
    "down": SOUTH,
    "left": WEST,
    "right": EAST,
}

_meipass = getattr(sys, "_MEIPASS", None)
_BASE_DIR = (
    Path(_meipass) if isinstance(_meipass, str)
    else Path(__file__).resolve().parents[1]
)
SPRITES_DIR = _BASE_DIR / "design" / "sprites" / "png"

PLAYER_SPEED = 6.0
GHOST_SPEED = 3.0
PLAYER_SIZE = 0.9
GHOST_SIZE = 0.9

PACGUM_SIZE = 0.5
SUPER_PACGUM_SIZE = 1

HUD_HEIGHT = 40
MAZE_PADDING = 40  # green margin kept around the maze, in pixels

INVINCIBLE_TIME = 3.0  # seconds of safety after respawn
CATCH_RADIUS = 0.5     # how close (in cells) the sprites must be to touch

LIGHT = (139, 172, 15)
