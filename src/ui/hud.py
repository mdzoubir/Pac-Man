from src.constants import HUD_HEIGHT
from src.ui.renderer import Renderer


class Hud():
    def __init__(self, renderer: Renderer) -> None:
        self.renderer = renderer

    def draw_hud(
            self, score: int, level: int, lives: int, time_left: float
    ) -> None:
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
