"""The in-game HUD bar drawn at the bottom of the window."""

from src.constants import HUD_HEIGHT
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
            self, score: int, level: int, lives: int, time_left: float
    ) -> None:
        """Draw the HUD bar with the score, level, lives and time.

        Args:
            score: The current score.
            level: The current level number.
            lives: The remaining lives.
            time_left: The seconds left in the level.
        """
        height = self.renderer.height - HUD_HEIGHT
        start = (self.renderer.width - 20) // 4
        self.renderer.draw_sprite_text(
            f"score: {score}", 10, height + 10, 3)
        self.renderer.draw_sprite_text(
            f"level: {level}", start, height + 10, 3)
        self.renderer.draw_sprite_text(
            f"lives: {lives}", start * 2, height + 10, 3)
        self.renderer.draw_sprite_text(
            f"time: {int(time_left)}", start * 3, height + 10, 3)
