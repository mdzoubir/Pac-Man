"""The game loop and state machine: menus, play, pause and end screens."""

from src.config_loader import Config
from src.constants import BACKGROUND_COLOR, KEY_TO_DIRECTION
from src.ui.hud import Hud
from src.ui.renderer import Renderer
from src.ui.menu import draw_main_menu, draw_highscores
from src.level import Level
from src.grid import Grid
from tests.fake_maze import REAL_MAZE
from src.ui.screens import draw_pause_menu, draw_end_screen
from src.highscore import HighscoreTable


class Game:
    """Owns the state machine, score, lives and the main loop."""

    def __init__(self, config: Config, renderer: Renderer) -> None:
        """Set up the menus, counters and the highscore table.

        Args:
            config: The validated configuration values.
            renderer: The window to draw on and read keys from.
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

    def run(self) -> None:
        """Process input, update active gameplay, and draw each frame."""
        dt = 0.0
        hud = Hud(self.renderer)
        try:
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
                                self.player_name = ""
                                self.game_over_selected = 0
                                self.lives = self.config.get("lives")
                                self.level_number = 1
                                self.time_left = float(
                                    self.config.get("level_max_time"))
                                self.level = Level(
                                    Grid(REAL_MAZE), self.config.values
                                )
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
                        elif key == "f2":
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
                            if self.level_number >= 10:
                                self.player_name = ""
                                self.game_over_selected = 0
                                self.state = "VICTORY"
                            else:
                                self.level_number += 1
                                self.level = Level(
                                    Grid(REAL_MAZE), self.config.values
                                )
                                self.time_left = float(
                                    self.config.get("level_max_time")
                                )
                                self.state = "PLAYING"
                    elif self.state in ("GAME_OVER", "VICTORY"):
                        if key in ("left", "right"):
                            self.game_over_selected = (
                                1 - self.game_over_selected)

                        elif key == "escape":
                            self.state = "HIGHSCORES"

                        elif key == "enter":
                            if self.game_over_selected == 1:
                                self.state = "HIGHSCORES"
                            else:
                                try:
                                    self.highscores.add(
                                        self.player_name, self.score)
                                    self.highscores.save()
                                except ValueError as error:
                                    print(f"Highscore error: {error}")
                                else:
                                    self.state = "HIGHSCORES"
                        if key == "backspace":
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

                if self.state == "PLAYING":
                    self.score += self.level.update(dt)
                    if self.level.player_caught():
                        self.lives = max(0, self.lives - 1)
                    self.time_left = max(0.0, self.time_left - dt)

                    if self.lives <= 0 or self.time_left <= 0:
                        self.player_name = ""
                        self.game_over_selected = 0
                        self.state = "GAME_OVER"
                    elif self.level.is_cleared():
                        self.state = "LEVEL_DONE"

                self.renderer.clear_screen(BACKGROUND_COLOR)

                if self.state == "MENU":
                    draw_main_menu(self.renderer, self.selected_option)
                elif self.state in ("PLAYING", "PAUSED"):
                    self.level.draw(self.renderer)
                    hud.draw_hud(
                        self.score, self.level_number,
                        self.lives, self.time_left)
                    if self.state == "PAUSED":
                        draw_pause_menu(
                            self.renderer, self.pause_selected_option)
                elif self.state == "INSTRUCTIONS":
                    self.renderer.draw_ui_image(
                        "ui/instructions.png", 0, 0,
                        self.renderer.width, self.renderer.height,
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
                        "YOU WIN!" if self.state == "VICTORY"
                        else "GAME OVER")

                    draw_end_screen(
                        self.renderer, title, self.score,
                        self.level_number, self.player_name,
                        self.game_over_selected,
                    )
                elif self.state == "HIGHSCORES":
                    draw_highscores(self.renderer, self.highscores.entries())
                dt = self.renderer.show_frame()
        finally:
            self.renderer.close()
