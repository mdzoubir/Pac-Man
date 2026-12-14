"""Menu navigation and drawing for the main menu and its pages."""

from src.config_loader import Config
from src.constants import BACKGROUND_COLOR, LIGHT, WALL_COLOR
from src.ui.renderer import Renderer


class Menu:
    """Own the menu cursor and draw the menu, instructions and highscores."""

    OPTIONS = ("START", "HIGHSCORES", "INSTRUCTIONS", "EXIT")

    def __init__(self, renderer: Renderer, config: Config) -> None:
        """Remember the shared renderer and config and select Start.

        Args:
            renderer: The window to draw the menu screens on.
            config: Game configuration used to display point values.
        """
        self.renderer = renderer
        self.config = config
        self.selected_option = 0

    def handle_key(self, key: str) -> str | None:
        """Move the cursor, or return the chosen action on Enter.

        Args:
            key: The normalized key name pressed during the current frame.

        Returns:
            The selected option identifier when Enter is pressed, or None
            otherwise.
        """
        if key == "down":
            self.selected_option = (self.selected_option + 1) % 4
        elif key == "up":
            self.selected_option = (self.selected_option - 1) % 4
        elif key == "enter":
            return self.OPTIONS[self.selected_option]
        return None

    def draw_main_menu(self) -> None:
        """Draw the main menu with its four options, one highlighted."""
        self.renderer.draw_image("ui/title-panel.png", 225, 90)
        self.renderer.draw_rectangle(495, 540, 810, 562)
        self.renderer.draw_rectangle(504, 549, 792, 544, BACKGROUND_COLOR)

        buttons = ("start-game", "highscores", "instructions", "exit")
        for i, name in enumerate(buttons):
            state = "selected" if self.selected_option == i else "normal"
            self.renderer.draw_image(
                f"ui/menu/{name}-{state}.png", 558, 585 + 121 * i,
            )

    def draw_instructions(self) -> None:
        """Draw the instructions artwork with the configured point values."""
        self.renderer.draw_image("ui/instructions.png", 0, 0)
        point_rows = (
            (720, "points_per_pacgum"),
            (800, "points_per_super_pacgum"),
            (880, "points_per_ghost"),
        )
        for row_y, key in point_rows:
            self.renderer.draw_rectangle(
                675, row_y, 202, 56, BACKGROUND_COLOR,
            )
            self.renderer.draw_sprite_text(
                str(self.config.get(key)), 697, row_y + 14,
                scale=4, shade="dark",
            )

    def draw_highscores(
        self,
        entries: list[tuple[str, int]],
    ) -> None:
        """Draw ranks 1-5 and 6-10 in two spacious leaderboard panels.

        Args:
            entries: Sorted list of (player_name, score) pairs, best first.
        """
        renderer = self.renderer
        renderer.draw_sprite_text(
            "HIGHSCORES", 641, 48, scale=11, shade="dark",
        )
        renderer.draw_rectangle(64, 168, 1672, 9, WALL_COLOR)

        for column in range(2):
            panel_x = 64 + column * 855
            renderer.draw_rectangle(panel_x, 224, 817, 144, WALL_COLOR)
            for label, dx in (("RANK", 25), ("NAME", 153), ("SCORE", 625)):
                renderer.draw_sprite_text(
                    label, panel_x + dx, 282, scale=4, shade="light",
                )

            for row in range(5):
                index = column * 5 + row
                row_y = 224 + (row + 1) * 144
                renderer.draw_rectangle(
                    panel_x, row_y, 817, 144,
                    LIGHT if row % 2 == 0 else BACKGROUND_COLOR,
                )
                if index < len(entries):
                    name, score = entries[index]
                    score_text = f"{score:05d}" if score <= 99999 else "99999+"
                else:
                    name, score_text = "----------", "-----"

                for text, dx in (
                    (f"{index + 1:02d}", 25), (name, 153), (score_text, 625),
                ):
                    renderer.draw_sprite_text(
                        text, panel_x + dx, row_y + 58, scale=4, shade="dark",
                    )

        renderer.draw_sprite_text(
            "ESC BACK TO MENU", 64, 1120, scale=3, shade="dark",
        )
