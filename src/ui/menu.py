"""Menu navigation and drawing for the main menu and its pages."""

from src.config_loader import Config
from src.constants import BACKGROUND_COLOR, LIGHT, WALL_COLOR
from src.ui.renderer import Renderer


class Menu:
    """Own the menu cursor and draw the menu, instructions and highscores."""

    OPTIONS = ("START", "HIGHSCORES", "INSTRUCTIONS", "EXIT")

    def __init__(self, renderer: Renderer, config: Config) -> None:
        """Remember the shared renderer and config and select Start."""
        self.renderer = renderer
        self.config = config
        self.selected_option = 0

    def handle_key(self, key: str) -> str | None:
        """Move the cursor, or return the chosen action on Enter."""
        if key == "down":
            self.selected_option = (
                self.selected_option + 1
            ) % len(self.OPTIONS)
        elif key == "up":
            self.selected_option = (
                self.selected_option - 1
            ) % len(self.OPTIONS)
        elif key == "enter":
            return self.OPTIONS[self.selected_option]
        return None

    def draw_main_menu(self) -> None:
        """Draw the main menu with its four options, one highlighted."""
        renderer = self.renderer
        selected_option = self.selected_option
        # The menu art was drawn for an 800x600 screen. s() turns those design
        # pixels into screen pixels so the menu scales with the window.
        scale = renderer.width / 800

        def s(value: int) -> int:
            """Scale a design pixel value to the current window size.

            Args:
                value: A length in the original 800x600 design.

            Returns:
                The length in screen pixels for the current window.
            """
            return int(value * scale)

        renderer.draw_ui_image(
            "ui/title-panel.png", s(100), s(40), s(606), s(140))

        menu_width = s(360)
        menu_height = s(250)
        menu_x = (renderer.width - menu_width) // 2
        menu_y = s(240)

        renderer.draw_rectangle(
            menu_x, menu_y, menu_width, menu_height, WALL_COLOR
        )

        renderer.draw_rectangle(
            menu_x + s(4), menu_y + s(4),
            menu_width - s(8), menu_height - s(8),
            BACKGROUND_COLOR
        )

        option_width = s(304)
        option_height = s(48)
        option_x = (renderer.width - option_width) // 2

        first_y = menu_y + s(20)
        row_spacing = s(54)

        start_y = first_y
        highscores_y = first_y + row_spacing
        instructions_y = first_y + row_spacing * 2
        exit_y = first_y + row_spacing * 3

        if selected_option == 0:
            renderer.draw_ui_image(
                "ui/menu/start-game-selected.png",
                option_x, start_y, option_width, option_height)
        else:
            renderer.draw_ui_image(
                "ui/menu/start-game-normal.png",
                option_x, start_y, option_width, option_height)
        if selected_option == 1:
            renderer.draw_ui_image(
                "ui/menu/highscores-selected.png",
                option_x, highscores_y, option_width, option_height)
        else:
            renderer.draw_ui_image(
                "ui/menu/highscores-normal.png",
                option_x, highscores_y, option_width, option_height)
        if selected_option == 2:
            renderer.draw_ui_image(
                "ui/menu/instructions-selected.png",
                option_x, instructions_y, option_width, option_height)
        else:
            renderer.draw_ui_image(
                "ui/menu/instructions-normal.png",
                option_x, instructions_y, option_width, option_height)
        if selected_option == 3:
            renderer.draw_ui_image(
                "ui/menu/exit-selected.png",
                option_x, exit_y, option_width, option_height)
        else:
            renderer.draw_ui_image(
                "ui/menu/exit-normal.png",
                option_x, exit_y, option_width, option_height)

        hint_x = s(12)
        hint_y = renderer.height - s(26)

        renderer.draw_ui_image(
            "ui/menu-hint.png", hint_x, hint_y, s(206), s(20))

    def draw_instructions(self) -> None:
        """Draw the instructions artwork with the configured point values."""
        renderer = self.renderer
        config = self.config
        renderer.draw_ui_image(
            "ui/instructions.png", 0, 0, renderer.width, renderer.height,
        )
        # Coordinates refer to the original 800x600 instructions artwork.
        scale_x = renderer.width / 800
        scale_y = renderer.height / 600
        text_scale = max(1, int(2 * min(scale_x, scale_y)))
        point_rows = (
            (360, "points_per_pacgum"),
            (400, "points_per_super_pacgum"),
            (440, "points_per_ghost"),
        )
        for row_y, key in point_rows:
            renderer.draw_rectangle(
                int(300 * scale_x), int(row_y * scale_y),
                int(90 * scale_x), int(28 * scale_y), BACKGROUND_COLOR,
            )
            renderer.draw_sprite_text(
                str(config.get(key)), int(310 * scale_x),
                int((row_y + 7) * scale_y), scale=text_scale, shade="dark",
            )

    def draw_highscores(
        self,
        entries: list[tuple[str, int]],
    ) -> None:
        """Draw ranks 1–5 and 6–10 in two spacious leaderboard panels."""
        renderer = self.renderer
        scale = min(renderer.width / 1000, renderer.height / 750)
        margin = int(40 * scale)
        gap = int(24 * scale)
        panel_width = (renderer.width - margin * 2 - gap) // 2
        table_y = int(140 * scale)
        row_height = (renderer.height - table_y - int(70 * scale)) // 6
        text_scale = max(2, int(3 * scale))
        text_offset_y = (row_height - 7 * text_scale) // 2

        title_scale = max(1, int(7 * scale))
        title_width = 47 * title_scale
        renderer.draw_sprite_text(
            "HIGHSCORES", (renderer.width - title_width) // 2, int(30 * scale),
            scale=title_scale, shade="dark",
        )
        renderer.draw_rectangle(
            margin, int(105 * scale), renderer.width - margin * 2,
            max(1, int(6 * scale)), WALL_COLOR,
        )

        for column in range(2):
            panel_x = margin + column * (panel_width + gap)
            rank_x = panel_x + int(16 * scale)
            name_x = panel_x + int(96 * scale)
            score_x = panel_x + panel_width - int(120 * scale)
            renderer.draw_rectangle(
                panel_x, table_y, panel_width, row_height, WALL_COLOR,
            )
            for label, x in (("RANK", rank_x), ("NAME", name_x),
                             ("SCORE", score_x)):
                renderer.draw_sprite_text(
                    label, x, table_y + text_offset_y,
                    scale=text_scale, shade="light",
                )

            for row in range(5):
                index = column * 5 + row
                row_y = table_y + (row + 1) * row_height
                renderer.draw_rectangle(
                    panel_x, row_y, panel_width, row_height,
                    LIGHT if row % 2 == 0 else BACKGROUND_COLOR,
                )
                if index < len(entries):
                    name, score = entries[index]
                    score_text = f"{score:05d}"
                else:
                    name, score_text = "----------", "-----"

                for text, x in ((f"{index + 1:02d}", rank_x),
                                (name, name_x), (score_text, score_x)):
                    renderer.draw_sprite_text(
                        text, x, row_y + text_offset_y,
                        scale=text_scale, shade="dark",
                    )

        renderer.draw_sprite_text(
            "ESC BACK TO MENU", margin,
            table_y + 6 * row_height + int(20 * scale),
            scale=max(1, int(2 * scale)), shade="dark",
        )
