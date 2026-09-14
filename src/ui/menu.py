"""Main menu, highscore view and instructions screen."""

from __future__ import annotations

from src.highscore import HighscoreTable
from src.ui.renderer import Renderer


MENU_ITEMS: tuple[str, ...] = (
    "Start Game",
    "View Highscores",
    "Instructions",
    "Exit",
)


def draw_main_menu(renderer: Renderer, selected: int,
                   table: HighscoreTable) -> None:
    """Draw the main menu with the highscore table underneath."""
    raise NotImplementedError


def draw_highscores(renderer: Renderer, table: HighscoreTable) -> None:
    """Draw the full top-ten list."""
    raise NotImplementedError


def draw_instructions(renderer: Renderer) -> None:
    """Draw the controls, the rules and the cheat key list."""
    raise NotImplementedError
