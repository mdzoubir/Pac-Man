"""The game loop and state machine: menus, play, pause and end screens."""

from src.config_loader import Config
from src.constants import BACKGROUND_COLOR, KEY_TO_DIRECTION
from src.ui.hud import Hud
from src.ui.renderer import Renderer
from src.ui.menu import draw_main_menu, draw_highscores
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

    def run(self) -> None:
        """Process input, update active gameplay, and draw each frame."""
        dt = 0.0
        hud = Hud(self.renderer)

        while self.running:
            for key in self.renderer.get_keys():
                if key == "quit":
                    self.running = False
                    break

                if self.state == "MENU":
                    if key == "down":
                        self.selected_option = (
                            self.selected_option + 1
                        ) % 4
                    elif key == "up":
                        self.selected_option = (
                            self.selected_option - 1
                        ) % 4
                    elif key == "enter":
                        if self.selected_option == 0:
                            self.score = 0
                            self.cheats = CheatMode()
                            self.player_name = ""
                            self.game_over_selected = 0
                            self.lives = self.config.get("lives")
                            self.level_number = 1
                            self.time_left = float(self.level_max_time)
                            self.level = self.create_level()
                            self.state = "PLAYING"
                        elif self.selected_option == 1:
                            self.state = "HIGHSCORES"
                        elif self.selected_option == 2:
                            self.state = "INSTRUCTIONS"
                        elif self.selected_option == 3:
                            self.running = False
                            break

                elif self.state in ("INSTRUCTIONS", "HIGHSCORES"):
                    if key == "escape":
                        self.state = "MENU"

                elif self.state == "PLAYING":
                    if key == "escape":
                        self.state = "MENU"
                    elif key == "p":
                        self.pause_selected_option = 0
                        self.state = "PAUSED"
                    elif key in KEY_TO_DIRECTION:
                        self.level.set_direction(KEY_TO_DIRECTION[key])
                    elif self.cheats.handle_key(key):
                        self.level.eat_all()

                elif self.state == "PAUSED":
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

                elif self.state == "LEVEL_DONE":
                    if key == "enter":
                        if self.level_number >= len(
                            self.config.get("levels")
                        ):
                            self.player_name = ""
                            self.game_over_selected = 0
                            self.state = "VICTORY"
                        else:
                            self.level_number += 1
                            self.level = self.create_level()
                            self.time_left = float(self.level_max_time)
                            self.state = "PLAYING"

                elif self.state in ("GAME_OVER", "VICTORY"):
                    if key in ("left", "right"):
                        self.game_over_selected = (
                            1 - self.game_over_selected
                        )
                    elif key == "escape":
                        self.state = "HIGHSCORES"
                    elif key == "enter":
                        if self.game_over_selected == 1:
                            self.state = "HIGHSCORES"
                        else:
                            try:
                                self.highscores.add(
                                    self.player_name, self.score
                                )
                                self.highscores.save()
                            except ValueError as error:
                                print(f"Highscore error: {error}")
                            else:
                                self.state = "HIGHSCORES"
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

            if not self.running:
                break

            # Update active gameplay.
            if self.state == "PLAYING":
                self.level.invincible = self.cheats.enabled
                self.score += self.level.update(dt)

                caught = self.level.player_caught()
                if caught:
                    self.lives = max(0, self.lives - 1)

                if not self.cheats.enabled:
                    self.time_left = max(0.0, self.time_left - dt)

                if self.lives <= 0 or self.time_left <= 0:
                    self.player_name = ""
                    self.game_over_selected = 0
                    self.state = "GAME_OVER"
                elif self.level.is_cleared():
                    self.state = "LEVEL_DONE"

            # Draw the current screen.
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
                self.renderer.draw_ui_image(
                    "ui/instructions.png",
                    0, 0,
                    self.renderer.width,
                    self.renderer.height,
                )

            elif self.state == "LEVEL_DONE":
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

            dt = self.renderer.show_frame()
