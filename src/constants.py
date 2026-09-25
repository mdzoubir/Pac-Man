"""Values shared by the whole game.

All the colours are here, so the whole game keeps the same style and a
colour is changed in one place. Colours are (red, green, blue).
"""

from typing import Dict, Tuple

Color = Tuple[int, int, int]

BACKGROUND_COLOR: Color = (0, 0, 0)
WALL_COLOR: Color = (33, 33, 222)
PACGUM_COLOR: Color = (255, 184, 151)
SUPER_PACGUM_COLOR: Color = (255, 255, 255)
PLAYER_COLOR: Color = (255, 255, 0)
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

# Speeds, in cells per second.
PLAYER_SPEED = 6.0
