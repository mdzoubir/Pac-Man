"""Values shared by the whole game.

All the colours are here, so the whole game keeps the same style and a
colour is changed in one place. Colours are (red, green, blue).
"""

from typing import Tuple

Color = Tuple[int, int, int]

BACKGROUND_COLOR: Color = (0, 0, 0)
WALL_COLOR: Color = (33, 33, 222)
PACGUM_COLOR: Color = (255, 184, 151)
SUPER_PACGUM_COLOR: Color = (255, 255, 255)
PLAYER_COLOR: Color = (255, 255, 0)
TEXT_COLOR: Color = (255, 255, 255)
