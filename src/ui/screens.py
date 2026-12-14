"""Object-oriented drawing for the pause and shared end screens."""

from src.ui.renderer import Renderer
from src.constants import LIGHT, WALL_COLOR, BACKGROUND_COLOR


class Screens:
    """Draw pause, game-over and victory panels on the shared renderer."""

    def __init__(self, renderer: Renderer) -> None:
        """Keep the existing renderer without opening another window.

        Args:
            renderer: The window to draw the pause and end screens on.
        """
        self.renderer = renderer

    def draw_pause_menu(self, selected_option: int) -> None:
        """Draw the pause panel with the Resume and Main Menu options.

        Args:
            selected_option: 0 for Resume, 1 for Main Menu (highlighted).
        """
        renderer = self.renderer
        renderer.draw_rectangle(607, 427, 585, 345, WALL_COLOR)
        renderer.draw_rectangle(616, 436, 567, 327, LIGHT)
        renderer.draw_sprite_text("PAUSED", 765, 463, 9, shade="dark")

        resume_sprite = (
            "ui/menu/resume-selected.png" if selected_option == 0
            else "ui/menu/resume-normal.png"
        )
        main_menu_sprite = (
            "ui/menu/main-menu-selected.png" if selected_option == 1
            else "ui/menu/main-menu-normal.png"
        )

        renderer.draw_image(resume_sprite, 637, 556)
        renderer.draw_image(main_menu_sprite, 637, 653)

    def draw_end_screen(
        self,
        title: str,
        score: int,
        level_number: int,
        player_name: str,
        game_over_selected: int,
        total_levels: int = 10,
    ) -> None:
        """Draw the game-over / victory screen with score and name entry.

        Args:
            title: The heading, e.g. "YOU WIN!" or "GAME OVER".
            score: The final score.
            level_number: The level reached.
            player_name: The name being typed in.
            game_over_selected: 0 for Save, 1 for Skip (highlighted).
            total_levels: Total number of configured levels.
        """
        renderer = self.renderer
        shift = 60
        title_x = 493 if title == "YOU WIN!" else 405
        renderer.draw_sprite_text(title, title_x, 90, scale=22, shade="dark")

        renderer.draw_rectangle(525, 345, 750, 225 - shift, WALL_COLOR)
        renderer.draw_rectangle(531, 351, 738, 213 - shift, LIGHT)

        renderer.draw_sprite_text("SCORE", 561, 381, scale=4, shade="dark")
        renderer.draw_sprite_text(
            f"{score:05d}", 1050, 381, scale=4, shade="dark",
        )
        renderer.draw_sprite_text("LEVEL", 561, 441, scale=4, shade="dark")
        renderer.draw_sprite_text(
            f"{level_number:02d}/{total_levels}",
            1050, 441, scale=4, shade="dark",
        )

        renderer.draw_sprite_text(
            "YOUR NAME", 799, 607 - shift, scale=4, shade="dark",
        )
        for index in range(10):
            slot_x = 574 + index * 66
            slot_color = WALL_COLOR if index == len(player_name) else LIGHT
            renderer.draw_rectangle(slot_x, 667 - shift, 57, 69, slot_color)
            if index < len(player_name):
                renderer.draw_sprite_text(
                    player_name[index], slot_x + 15, 685 - shift,
                    scale=4, shade="dark",
                )
        renderer.draw_sprite_text(
            "A-Z 0-9 SPACE MAX 10 BACKSPACE DELETES",
            634, 760 - shift, scale=3, shade="dark",
        )

        for index, (label, button_x) in enumerate(
            (("SAVE", 585), ("SKIP", 915))
        ):
            selected = game_over_selected == index
            renderer.draw_rectangle(
                button_x, 841 - shift, 300, 75, WALL_COLOR)
            if not selected:
                renderer.draw_rectangle(
                    button_x + 6, 847 - shift, 288, 63, BACKGROUND_COLOR,
                )
            renderer.draw_sprite_text(
                label, button_x + 105, 862 - shift,
                scale=4, shade="light" if selected else "dark",
            )
