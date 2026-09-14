"""Pause, game over, victory and name entry screens."""

from __future__ import annotations

from src.ui.renderer import Renderer


def draw_pause(renderer: Renderer, selected: int) -> None:
    """Draw the pause menu: Resume / Return to main menu."""
    raise NotImplementedError


def draw_game_over(renderer: Renderer, score: int) -> None:
    """Draw the game over screen with the final score."""
    raise NotImplementedError


def draw_victory(renderer: Renderer, score: int) -> None:
    """Draw the victory screen with the final score."""
    raise NotImplementedError


def draw_name_entry(renderer: Renderer, typed: str, score: int) -> None:
    """Draw the name prompt shown after a win or a loss.

    Input is constrained to alphanumeric characters and spaces, up to
    MAX_NAME_LENGTH, at the keystroke level.
    """
    raise NotImplementedError
