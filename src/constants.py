"""Values shared by the whole game.

Types, colours, directions, keys and speeds are all here, so they are
changed in one place. Colours are (red, green, blue).
"""

from typing import Dict, Tuple

# A cell of the maze, as (x, y): x is the column, y is the row.
Position = Tuple[int, int]
Color = Tuple[int, int, int]

BACKGROUND_COLOR: Color = (155, 188, 15)
WALL_COLOR: Color = (15, 56, 15)
PACGUM_COLOR: Color = (48, 98, 48)
SUPER_PACGUM_COLOR: Color = (15, 56, 15)
PLAYER_COLOR: Color = (255, 255, 0)
TEXT_COLOR: Color = (255, 255, 255)
COLOR_42: Color = (48, 98, 48)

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

# Key name (from Renderer.get_keys) -> direction.
KEY_TO_DIRECTION: Dict[str, int] = {
    "up": NORTH,
    "down": SOUTH,
    "left": WEST,
    "right": EAST,
}

# Speeds, in cells per second.
PLAYER_SPEED = 6.0
