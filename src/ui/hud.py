"""In-game heads-up display: score, lives, level and remaining time."""

from __future__ import annotations

from src.ui.renderer import Renderer


def draw_hud(renderer: Renderer, score: int, lives: int, level: int,
             time_left: float, cheats_on: bool) -> None:
    """Draw the HUD bar.

    The HUD is visible at all times during gameplay.

    Args:
        renderer: Active renderer.
        score: Current score.
        lives: Remaining lives.
        level: One-based level number.
        time_left: Seconds remaining in the level.
        cheats_on: Whether to show the cheat-mode indicator.
    """
    raise NotImplementedError
