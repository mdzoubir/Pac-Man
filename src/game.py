"""Application state machine and main loop."""

from __future__ import annotations

from src.config_loader import Config
from src.constants import GameState


class Game:
    """Owns the game state, the level sequence and the main loop."""

    def __init__(self, config: Config) -> None:
        """Initialise the game from a validated configuration."""
        self.config = config
        self.state = GameState.MAIN_MENU
        self.score: int = 0
        self.lives: int = config.lives
        self.level_index: int = 0

    def run(self) -> None:
        """Run the main loop until the state becomes QUIT."""
        raise NotImplementedError

    def handle_input(self) -> None:
        """Dispatch input events according to the current state."""
        raise NotImplementedError

    def update(self, dt: float) -> None:
        """Advance the simulation by `dt` seconds."""
        raise NotImplementedError

    def render(self) -> None:
        """Draw the current state."""
        raise NotImplementedError

    def start_new_game(self) -> None:
        """Reset score, lives and level index, then enter PLAYING."""
        raise NotImplementedError

    def next_level(self) -> None:
        """Advance to the next level, or trigger VICTORY if it was last."""
        raise NotImplementedError

    def lose_life(self) -> None:
        """Remove one life and respawn, or trigger GAME_OVER."""
        raise NotImplementedError
