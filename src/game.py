from src.config_loader import Config
from src.constants import BACKGROUND_COLOR, KEY_TO_DIRECTION
from src.ui.hud import Hud
from src.ui.renderer import Renderer
from src.ui.menu import draw_main_menu
from src.level import Level
from src.grid import Grid
from tests.fake_maze import REAL_MAZE
from src.ui.screens import draw_pause_menu


class Game:
    def __init__(self, config: Config, renderer: Renderer) -> None:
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

                if not self.running:
                    break

                if self.state == "PLAYING":
                    self.score += self.level.update(dt)
                    if (self.level.player_caught()):
                        self.lives -= 1
                    if self.lives <= 0:
                        self.state = "GAME_OVER"
                    self.time_left = max(0.0, self.time_left - dt)

                    if self.time_left <= 0:
                        self.state = "GAME_OVER"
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
                dt = self.renderer.show_frame()
        finally:
            self.renderer.close()
