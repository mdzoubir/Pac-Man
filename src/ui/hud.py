"""The in-game HUD bar drawn at the bottom of the window."""

from src.constants import HUD_HEIGHT, LIGHT, WALL_COLOR
from src.ui.renderer import Renderer

MARGIN = 30          # side padding of the bar, in pixels
SCALE = 3            # glyph scale of the HUD text
GLYPH_HEIGHT = 7     # native height of a font glyph, for centring
RULE = 3             # thickness of the bright border lines


class Hud:
    """Draws the HUD bar: score, level, lives and time left."""

    def __init__(self, renderer: Renderer) -> None:
        """Remember the renderer to draw on.

        Args:
            renderer: The window to draw the HUD on.
        """
        self.renderer = renderer

    def draw_hud(
            self, score: int, level: int, lives: int, time_left: float,
            cheat_active: bool = False, total_levels: int = 10,
    ) -> None:
        """Draw the HUD bar: score, level, lives and time, in four slots.

        The bar is a dark panel with a bright top rule and thin dividers
        between the four sections, with arcade-style numbers.

        Args:
            score: The current score.
            level: The current level number.
            lives: The remaining lives.
            time_left: The seconds left in the level.
            cheat_active: Whether to show the cheat indicator in the bar.
            total_levels: Total number of configured levels.
        """
        r = self.renderer
        top = r.height - HUD_HEIGHT
        text_scale = 2 if cheat_active else SCALE
        text_y = (top + RULE + 2 if cheat_active
                  else top + (HUD_HEIGHT - GLYPH_HEIGHT * text_scale) // 2)
        slot = (r.width - 2 * MARGIN) // 4
        seconds = int(time_left)
        items = [
            f"SCORE {score:06d}",
            f"LV {level:02d}/{total_levels}",
            f"LIVES {lives}",
            f"TIME {seconds // 60:02d}:{seconds % 60:02d}",
        ]

        r.draw_rectangle(0, top, r.width, HUD_HEIGHT, WALL_COLOR)
        r.draw_rectangle(0, top, r.width, RULE, LIGHT)

        for i, text in enumerate(items):
            x = MARGIN + slot * i
            if i > 0:
                r.draw_rectangle(x, top + 10, 2, HUD_HEIGHT - 20, LIGHT)
                x += 16
            r.draw_sprite_text(text, x, text_y, text_scale, "light")

        if cheat_active:
            r.draw_sprite_text("CHEAT ON", MARGIN, top + 24, 2, "light")
