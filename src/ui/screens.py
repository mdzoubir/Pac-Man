"""Object-oriented drawing for the pause and shared end screens."""

from src.ui.renderer import Renderer
from src.constants import LIGHT, WALL_COLOR, BACKGROUND_COLOR


class Screens:
    """Draw pause, game-over and victory panels on the shared renderer."""

    def __init__(self, renderer: Renderer) -> None:
        """Keep the existing renderer without opening another window."""
        self.renderer = renderer

    def _scale(self, value: int) -> int:
        """Scale a length from the 1200x800 reference window."""
        return int(value * min(self.renderer.width / 1200,
                               self.renderer.height / 800))

    def draw_pause_menu(self, selected_option: int) -> None:
        """Draw the pause panel with the Resume and Main Menu options.

        Args:
            selected_option: 0 for Resume, 1 for Main Menu (highlighted).
        """
        renderer = self.renderer
        s = self._scale

        scale = s(6)
        title_width = s(120)
        title_height = 7 * scale

        panel_width = s(390)
        panel_height = s(230)

        option_width = s(350)
        option_height = s(55)

        panel_x = (renderer.width - panel_width) // 2
        panel_y = (renderer.height - panel_height) // 2

        renderer.draw_rectangle(
            panel_x, panel_y, panel_width, panel_height, WALL_COLOR)
        renderer.draw_rectangle(
            panel_x + s(6), panel_y + s(6),
            panel_width - s(12), panel_height - s(12),
            LIGHT,
        )

        title_x = panel_x + (panel_width - title_width) // 2
        option_x = panel_x + (panel_width - option_width) // 2

        top_padding = s(24)
        title_to_options_gap = s(20)
        option_gap = s(10)

        title_y = panel_y + top_padding
        resume_y = title_y + title_height + title_to_options_gap
        main_menu_y = resume_y + option_height + option_gap

        renderer.draw_sprite_text(
            "PAUSED", title_x - s(30), title_y, scale, shade="dark")

        resume_sprite = (
            "ui/menu/resume-selected.png" if selected_option == 0
            else "ui/menu/resume-normal.png"
        )
        main_menu_sprite = (
            "ui/menu/main-menu-selected.png" if selected_option == 1
            else "ui/menu/main-menu-normal.png"
        )

        renderer.draw_ui_image(
            resume_sprite, option_x, resume_y, option_width, option_height)
        renderer.draw_ui_image(
            main_menu_sprite, option_x, main_menu_y,
            option_width, option_height)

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
        s = self._scale

        panel_width = s(500)
        panel_height = s(150)
        panel_x = (renderer.width - panel_width) // 2
        panel_y = renderer.height // 2 - s(170)

        label_x = panel_x + s(24)
        value_x = panel_x + s(350)

        score_y = panel_y + s(24)
        level_y = panel_y + s(64)
        rank_y = panel_y + s(104)

        title_scale = s(15)
        # Glyph widths include the text renderer's overlapping spacing.
        title_width = (37 if title == "YOU WIN!" else 45) * title_scale
        title_x = (renderer.width - title_width) // 2
        title_y = panel_y - s(170)
        renderer.draw_sprite_text(
            title, title_x, title_y,
            scale=title_scale, shade="dark",
        )

        renderer.draw_rectangle(
            panel_x, panel_y, panel_width, panel_height, WALL_COLOR
        )
        renderer.draw_rectangle(
            panel_x + s(4), panel_y + s(4),
            panel_width - s(8), panel_height - s(8), LIGHT
        )

        renderer.draw_sprite_text(
            "SCORE", label_x, score_y, scale=s(3), shade="dark"
        )
        renderer.draw_sprite_text(
            f"{score:05d}", value_x, score_y, scale=s(3), shade="dark"
        )
        renderer.draw_sprite_text(
            "LEVEL", label_x, level_y, scale=s(3), shade="dark"
        )
        renderer.draw_sprite_text(
            f"{level_number:02d}/{total_levels}",
            value_x, level_y, scale=s(3), shade="dark"
        )
        renderer.draw_sprite_text(
            "RANK", label_x, rank_y, scale=s(3), shade="dark"
        )

        slot_width = s(38)
        slot_height = s(46)
        slot_gap = s(6)

        row_width = 10 * slot_width + 9 * slot_gap
        row_x = (renderer.width - row_width) // 2
        row_y = panel_y + panel_height + s(35)
        slots_y = row_y + s(30)

        renderer.draw_sprite_text(
            "YOUR NAME", row_x + s(150), row_y - s(10),
            scale=s(3), shade="dark",
        )
        for index in range(10):
            slot_x = row_x + index * (slot_width + slot_gap)
            slot_color = WALL_COLOR if index == len(player_name) else LIGHT
            renderer.draw_rectangle(
                slot_x, slots_y, slot_width, slot_height, slot_color
            )
            if index < len(player_name):
                renderer.draw_sprite_text(
                    player_name[index],
                    slot_x + s(10), slots_y + s(12),
                    scale=s(3), shade="dark",
                )
        renderer.draw_sprite_text(
            "A-Z 0-9 SPACE MAX 10 BACKSPACE DELETES",
            row_x + s(40), slots_y + slot_height + s(16),
            scale=s(2), shade="dark",
        )

        button_width = s(200)
        button_height = s(50)
        button_gap = s(20)

        buttons_x = (
            renderer.width - (button_width * 2 + button_gap)
        ) // 2
        buttons_y = slots_y + slot_height + s(70)

        save_x = buttons_x
        skip_x = save_x + button_width + button_gap

        for index, (label, button_x) in enumerate(
            (("SAVE", save_x), ("SKIP", skip_x))
        ):
            selected = game_over_selected == index

            renderer.draw_rectangle(
                button_x, buttons_y, button_width, button_height, WALL_COLOR
            )

            if not selected:
                renderer.draw_rectangle(
                    button_x + s(4), buttons_y + s(4),
                    button_width - s(8), button_height - s(8),
                    BACKGROUND_COLOR,
                )

            renderer.draw_sprite_text(
                label, button_x + s(70), buttons_y + s(14),
                scale=s(3),
                shade="light" if selected else "dark",
            )
