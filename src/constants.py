"""Values shared by the whole game.

Types, colours, directions, keys and speeds are all here, so they are
changed in one place. Colours are (red, green, blue).
"""

from typing import Dict, Tuple
from pathlib import Path

Position = Tuple[int, int]
Color = Tuple[int, int, int]

BACKGROUND_COLOR: Color = (155, 188, 15)
WALL_COLOR: Color = (15, 56, 15)
TEXT_COLOR: Color = (255, 255, 255)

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

# A direction -> the opposite direction, for the "don't turn back the way
# you came" rule (a ghost only reverses when it has no other choice).
OPPOSITE: Dict[int, int] = {
    NORTH: SOUTH,
    SOUTH: NORTH,
    EAST: WEST,
    WEST: EAST,
}

# Key name (from Renderer.get_keys) -> direction.
KEY_TO_DIRECTION: Dict[str, int] = {
    "up": NORTH,
    "down": SOUTH,
    "left": WEST,
    "right": EAST,
}

DIRECTION_NAMES: Dict[int, str] = {
    NORTH: "up",
    EAST: "right",
    SOUTH: "down",
    WEST: "left",
}

SPRITES_DIR = (
    Path(__file__).resolve().parents[1] / "design" / "sprites" / "png"
)
SPRITE_SUFFIX = "@4x"

PLAYER_SPEED = 6.0
GHOST_SPEED = 3
PLAYER_SIZE = 0.9
GHOST_SIZE = 0.9

PACGUM_SIZE = 0.5
SUPER_PACGUM_SIZE = 1

HUD_HEIGHT = 40

INVINCIBLE_TIME = 3.0  # seconds of safety after respawen
RUN_AWAY_DURATION = 5.0

GHOST_RESPAWN_DELAY = 5.0

DARK = (15, 56, 15)
LIGHT = (139, 172, 15)
