from src.config_loader import Config
from src.constants import BACKGROUND_COLOR
from src.ui.renderer import Renderer
from src.ui.menu import draw_main_menu
from src.level import Level
from src.grid import Grid
from tests.fake_maze import REAL_MAZE


class Game:
    def __init__(self, config: Config, renderer: Renderer) -> None:
        self.renderer = renderer
        self.config = config
        self.state = "MENU"
        self.running = True
        self.selected_option = 0

    def run(self) -> None:
        """Process input, update active gameplay, and draw each frame."""
        dt = 0.0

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
                            self.state = "PAUSED"
                        elif key in KEY_TO_DIRECTION:
                            self.level.set_direction(KEY_TO_DIRECTION[key])

                    elif self.state == "PAUSED":
                        if key == "escape":
                            self.state = "MENU"
                        elif key == "p":
                            self.state = "PLAYING"

            self.renderer.clear_screen(BACKGROUND_COLOR)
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

                # 2. Advance gameplay only while playing.
                if self.state == "PLAYING":
                    self.level.update(dt)

                # 3. Draw the current screen, including any pause overlay.
                self.renderer.clear_screen(BACKGROUND_COLOR)

                if self.state == "MENU":
                    draw_main_menu(self.renderer, self.selected_option)
                elif self.state in ("PLAYING", "PAUSED"):
                    self.level.draw(self.renderer)
                    if self.state == "PAUSED":
                        self.renderer.draw_text(
                            "PAUSED", self.renderer.width // 2 - 60,
                            self.renderer.height // 2 - 18,
                        )
                elif self.state == "INSTRUCTIONS":
                    self.renderer.draw_ui_image(
                        "ui/instructions.png", 0, 0,
                        self.renderer.width, self.renderer.height,
                    )

                dt = self.renderer.show_frame()
        finally:
            self.renderer.close()
