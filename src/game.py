from src.config_loader import Config
from src.ui.renderer import Renderer
from src.ui.menu import draw_main_menu
from src.level import Level
from src.grid import Grid
from src.constants import KEY_TO_DIRECTION
from tests.fake_maze import REAL_MAZE


class Game:
    def __init__(self, config: Config, renderer: Renderer) -> None:
        self.renderer = renderer
        self.config = config
        self.state = "MENU"
        self.running = True
        self.selected_option = 0

    def run(self) -> None:
        dt = 0.0

        while self.running:
            for key in self.renderer.get_keys():
                if key == "quit":
                    self.running = False

                elif self.state == "MENU":
                    if key == "down":
                        self.selected_option = (self.selected_option + 1) % 4
                    elif key == "up":
                        self.selected_option = (self.selected_option - 1) % 4
                    elif key == "enter":
                        if self.selected_option == 0:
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

                elif self.state == "PLAYING":
                    if key == "escape" or key == "p":
                        self.state = "PAUSED"
                    elif key in KEY_TO_DIRECTION:
                        self.level.set_direction(KEY_TO_DIRECTION[key])

                elif self.state in ("INSTRUCTIONS", "HIGHSCORES"):
                    if key == "escape":
                        self.state = "MENU"

            if not self.running:
                break

            if self.state == "PLAYING":
                self.level.update(dt)

            self.renderer.clear_screen((155, 188, 15))

            if self.state == "MENU":
                draw_main_menu(self.renderer, self.selected_option)
            elif self.state == "PLAYING":
                self.level.draw(self.renderer)
            elif self.state == "INSTRUCTIONS":
                self.renderer.draw_ui_image(
                    "ui/instructions.png", 0, 0,
                    self.renderer.width, self.renderer.height
                )
            elif self.state == "PAUSED":
                self.level.draw(self.renderer)
                # i have to make the mase bold 
                
            dt = self.renderer.show_frame()

        self.renderer.close()
