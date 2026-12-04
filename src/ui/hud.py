"""The in-game HUD bar drawn at the bottom of the window."""

from src.constants import HUD_HEIGHT, LIGHT
from src.ui.renderer import Renderer


class Hud:
    """Draws the HUD bar: score, level, lives and time left."""

    def __init__(self, renderer: Renderer) -> None:
        """Remember the renderer to draw on.

        Args:
            renderer: The window to draw the HUD on.
        """
        self.renderer = renderer

    def draw_hud(
        self,
        score: int,
        level: int,
        lives: int,
        time_left: float,
        cheat_active: bool = False,
        total_levels: int = 10,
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
        center_y = top + (HUD_HEIGHT - 21) // 2
        mins, secs = divmod(int(time_left), 60)

        items = [
            f"SCORE {score:06d}",
            f"LEVEL {level:02d}/{total_levels}",
            f"LIVES {lives}",
            f"TIME {mins:02d}:{secs:02d}",
        ]
        if cheat_active:
            items.append("CHEAT ON")

        slot = (r.width - 60) // len(items)

        r.draw_rectangle(0, top, r.width, HUD_HEIGHT)

        for i, text in enumerate(items):
            x = 30 + slot * i
            if i > 0:
                r.draw_rectangle(x, top + 10, 2, HUD_HEIGHT - 20, LIGHT)
                x += 16
            r.draw_sprite_text(text, x, center_y, 3, "light")
