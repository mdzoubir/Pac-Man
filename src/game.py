"""The game loop and state machine: menus, play, pause and end screens."""

from src.config_loader import Config
from src.constants import BACKGROUND_COLOR, KEY_TO_DIRECTION
from src.ui.hud import Hud
from src.ui.renderer import Renderer
from src.ui.menu import draw_main_menu, draw_highscores, draw_instructions
from src.level import Level
from src.maze import generate_maze
from src.ui.screens import draw_pause_menu, draw_end_screen
from src.highscore import HighscoreTable
from src.cheat import CheatMode


class Game:
    """Owns the state machine, score, lives and the main loop."""

    def __init__(self, config: Config, renderer: Renderer) -> None:
        """Store dependencies and initialize menus and session state.

        Args:
            config: The validated game configuration.
            renderer: The window to read input from and draw on.
        """
        self.renderer = renderer
        self.config = config
        self.state = "MENU"
        self.running = True
        self.selected_option = 0
        self.pause_selected_option = 0
        self.score = 0
        self.lives = config.get("lives")
        self.level_max_time = config.get("level_max_time")
        self.level_number = 1
        self.player_name = ""
        self.game_over_selected = 0
        self.highscores = HighscoreTable(
            config.get("highscore_filename")
        )
        self.highscores.load()
        self.cheats = CheatMode()

    def create_level(self) -> Level:
        """Use the configured seed for level one and random seeds afterward.

        Returns:
            A new Level built from this level number's maze.
        """
        dimensions = self.config.get("levels")[self.level_number - 1]
        seed = self.config.get("seed") if self.level_number == 1 else None
        grid = generate_maze(
            dimensions["width"], dimensions["height"], seed,
        )
        return Level(grid, self.config.values)

    def start_new_game(self) -> None:
        """Reset the session and start level one."""
        self.score = 0
        self.cheats = CheatMode()
        self.player_name = ""
        self.game_over_selected = 0
        self.lives = self.config.get("lives")
        self.level_number = 1
        self.time_left = float(self.level_max_time)
        self.level = self.create_level()
        self.state = "PLAYING"

    def _enter_end_screen(self, state: str) -> None:
        """Reset the name entry and show GAME_OVER or VICTORY.

        Args:
            state: The end screen to show, "GAME_OVER" or "VICTORY".
        """
        self.player_name = ""
        self.game_over_selected = 0
        self.state = state

    def run(self) -> None:
        """Process input, update active gameplay, and draw each frame."""
        dt = 0.0
        hud = Hud(self.renderer)

        while self.running:
            self._handle_input()
            if not self.running:
                break
            self._update(dt)
            self._draw(hud)
            dt = self.renderer.show_frame()

    def _handle_input(self) -> None:
        """Read this frame's keys and route them to the current state."""
        for key in self.renderer.get_keys():
            if key == "quit":
                self.running = False
                return

            if self.state == "MENU":
                self._menu_keys(key)
            elif self.state in ("INSTRUCTIONS", "HIGHSCORES"):
                if key == "escape":
                    self.state = "MENU"
            elif self.state == "PLAYING":
                self._playing_keys(key)
            elif self.state == "PAUSED":
                self._paused_keys(key)
            elif self.state == "LEVEL_DONE":
                self._level_done_keys(key)
            elif self.state in ("GAME_OVER", "VICTORY"):
                self._end_screen_keys(key)

            if not self.running:
                return

    def _menu_keys(self, key: str) -> None:
        """Move the menu cursor or act on the selected option.

        Args:
            key: The name of the key pressed.
        """
        if key == "down":
            self.selected_option = (self.selected_option + 1) % 4
        elif key == "up":
            self.selected_option = (self.selected_option - 1) % 4
        elif key == "enter":
            if self.selected_option == 0:
                self.start_new_game()
            elif self.selected_option == 1:
                self.state = "HIGHSCORES"
            elif self.selected_option == 2:
                self.state = "INSTRUCTIONS"
            elif self.selected_option == 3:
                self.running = False

    def _playing_keys(self, key: str) -> None:
        """Pause, leave, steer the player, or trigger the cheat.

        Args:
            key: The name of the key pressed.
        """
        if key == "escape":
            self.state = "MENU"
        elif key == "p":
            self.pause_selected_option = 0
            self.state = "PAUSED"
        elif key in KEY_TO_DIRECTION:
            self.level.set_direction(KEY_TO_DIRECTION[key])
        elif self.cheats.handle_key(key):
            self.level.eat_all()

    def _paused_keys(self, key: str) -> None:
        """Navigate the pause menu or resume the game.

        Args:
            key: The name of the key pressed.
        """
        if key in ("up", "down"):
            self.pause_selected_option = (
                self.pause_selected_option + 1
            ) % 2
        elif key == "enter":
            if self.pause_selected_option == 0:
                self.state = "PLAYING"
            else:
                self.state = "MENU"
        elif key == "p":
            self.state = "PLAYING"
        elif key == "escape":
            self.state = "MENU"

    def _level_done_keys(self, key: str) -> None:
        """On Enter, go to the next level or win the game.

        Args:
            key: The name of the key pressed.
        """
        if key != "enter":
            return
        if self.level_number >= len(self.config.get("levels")):
            self._enter_end_screen("VICTORY")
        else:
            self.level_number += 1
            self.level = self.create_level()
            self.time_left = float(self.level_max_time)
            self.state = "PLAYING"

    def _end_screen_keys(self, key: str) -> None:
        """Enter a name and choose to save the score or skip.

        Args:
            key: The name of the key pressed.
        """
        if key in ("left", "right"):
            self.game_over_selected = 1 - self.game_over_selected
        elif key == "escape":
            self.state = "HIGHSCORES"
        elif key == "enter":
            if self.game_over_selected == 1:
                self.state = "HIGHSCORES"
            else:
                self._save_score()
        elif key == "backspace":
            self.player_name = self.player_name[:-1]
        elif key == "space":
            if len(self.player_name) < 10:
                self.player_name += " "
        elif (
            len(key) == 1
            and key in "abcdefghijklmnopqrstuvwxyz0123456789"
        ):
            if len(self.player_name) < 10:
                self.player_name += key.upper()

    def _save_score(self) -> None:
        """Add the player's score to the highscores and save it."""
        try:
            self.highscores.add(self.player_name, self.score)
            self.highscores.save()
        except ValueError as error:
            print(f"Highscore error: {error}")
        else:
            self.state = "HIGHSCORES"

    def _update(self, dt: float) -> None:
        """Advance gameplay one frame while a level is being played.

        Args:
            dt: Time since the last frame, in seconds.
        """
        if self.state != "PLAYING":
            return

        self.level.invincible = self.cheats.enabled
        self.score += self.level.update(dt)

        if self.level.player_caught():
            self.lives = max(0, self.lives - 1)

        if not self.cheats.enabled:
            self.time_left = max(0.0, self.time_left - dt)

        if self.lives <= 0 or self.time_left <= 0:
            self._enter_end_screen("GAME_OVER")
        elif self.level.is_cleared():
            self.state = "LEVEL_DONE"

    def _draw(self, hud: Hud) -> None:
        """Draw the screen for the current state.

        Args:
            hud: The HUD bar drawn under the maze while playing.
        """
        self.renderer.clear_screen(BACKGROUND_COLOR)

        if self.state == "MENU":
            draw_main_menu(self.renderer, self.selected_option)

        elif self.state in ("PLAYING", "PAUSED"):
            self.level.draw(self.renderer)
            hud.draw_hud(
                self.score,
                self.level_number,
                self.lives,
                self.time_left,
                cheat_active=self.cheats.enabled,
                total_levels=len(self.config.get("levels")),
            )
            if self.state == "PAUSED":
                draw_pause_menu(
                    self.renderer, self.pause_selected_option
                )

        elif self.state == "INSTRUCTIONS":
            draw_instructions(self.renderer, self.config)

        elif self.state == "LEVEL_DONE":
            self._draw_level_done()

        elif self.state in ("GAME_OVER", "VICTORY"):
            title = (
                "YOU WIN!"
                if self.state == "VICTORY"
                else "GAME OVER"
            )
            draw_end_screen(
                self.renderer,
                title,
                self.score,
                self.level_number,
                self.player_name,
                self.game_over_selected,
                total_levels=len(self.config.get("levels")),
            )

        elif self.state == "HIGHSCORES":
            draw_highscores(
                self.renderer, self.highscores.entries()
            )

    def _draw_level_done(self) -> None:
        """Draw the 'level clear' message."""
        self.renderer.draw_sprite_text(
            f"LEVEL {self.level_number:02d} CLEAR!",
            self.renderer.width // 2 - 180,
            self.renderer.height // 2 - 60,
            scale=5, shade="dark",
        )
        self.renderer.draw_sprite_text(
            "ENTER TO CONTINUE",
            self.renderer.width // 2 - 140,
            self.renderer.height // 2 + 30,
            scale=3, shade="dark",
        )
