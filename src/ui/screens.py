"""The pause menu and the game-over / victory end screens."""

from src.ui.renderer import Renderer
from src.constants import LIGHT, WALL_COLOR, BACKGROUND_COLOR


def draw_pause_menu(renderer: Renderer, selected_option: int) -> None:
    """Draw the pause panel with the Resume and Main Menu options.

    Args:
        renderer: The window to draw on.
        selected_option: 0 for Resume, 1 for Main Menu (highlighted).
    """
    scale = 6
    title_width = 120
    title_height = 7 * scale

    panel_width = 390
    panel_height = 230

    option_width = 350
    option_height = 55

    panel_x = (renderer.width - panel_width) // 2
    panel_y = (renderer.height - panel_height) // 2

    renderer.draw_rectangle(
        panel_x, panel_y, panel_width, panel_height, WALL_COLOR)
    renderer.draw_rectangle(
        panel_x + 6, panel_y + 6,
        panel_width - 12, panel_height - 12,
        LIGHT,
    )

    title_x = panel_x + (panel_width - title_width) // 2
    option_x = panel_x + (panel_width - option_width) // 2

    top_padding = 24
    title_to_options_gap = 20
    option_gap = 10

    title_y = panel_y + top_padding
    resume_y = title_y + title_height + title_to_options_gap
    main_menu_y = resume_y + option_height + option_gap

    renderer.draw_sprite_text(
        "PAUSED", title_x - 30, title_y, scale, shade="dark")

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
    renderer: Renderer,
    title: str,
    score: int,
    level_number: int,
    player_name: str,
    game_over_selected: int,
    total_levels: int = 10,
) -> None:
    """Draw the game-over / victory screen with score and name entry.

    Args:
        renderer: The window to draw on.
        title: The heading, e.g. "YOU WIN!" or "GAME OVER".
        score: The final score.
        level_number: The level reached.
        player_name: The name being typed in.
        game_over_selected: 0 for Save, 1 for Skip (highlighted).
        total_levels: Total number of configured levels.
    """
    panel_width = 500
    panel_height = 150
    panel_x = (renderer.width - panel_width) // 2
    panel_y = renderer.height // 2 - 170

    label_x = panel_x + 24
    value_x = panel_x + 350

    score_y = panel_y + 24
    level_y = panel_y + 64
    rank_y = panel_y + 104

    title_scale = 15
    # Original glyph widths, including the text renderer's overlapping spacing.
    title_width = (37 if title == "YOU WIN!" else 45) * title_scale
    title_x = (renderer.width - title_width) // 2
    title_y = panel_y - 170
    renderer.draw_sprite_text(
        title, title_x, title_y,
        scale=title_scale, shade="dark",
    )

    renderer.draw_rectangle(
        panel_x, panel_y, panel_width, panel_height, WALL_COLOR
    )
    renderer.draw_rectangle(
        panel_x + 4, panel_y + 4,
        panel_width - 8, panel_height - 8, LIGHT
    )

    renderer.draw_sprite_text(
        "SCORE", label_x, score_y, scale=3, shade="dark"
    )
    renderer.draw_sprite_text(
        f"{score:05d}", value_x, score_y, scale=3, shade="dark"
    )
    renderer.draw_sprite_text(
        "LEVEL", label_x, level_y, scale=3, shade="dark"
    )
    renderer.draw_sprite_text(
        f"{level_number:02d}/{total_levels}",
        value_x, level_y, scale=3, shade="dark"
    )
    renderer.draw_sprite_text(
        "RANK", label_x, rank_y, scale=3, shade="dark"
    )

    slot_width = 38
    slot_height = 46
    slot_gap = 6

    row_width = 10 * slot_width + 9 * slot_gap
    row_x = (renderer.width - row_width) // 2
    row_y = panel_y + panel_height + 35
    slots_y = row_y + 30

    renderer.draw_sprite_text(
        "YOUR NAME", row_x + 150, row_y - 10, scale=3, shade="dark"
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
                slot_x + 10, slots_y + 12,
                scale=3, shade="dark",
            )
    renderer.draw_sprite_text(
        "A-Z 0-9 SPACE MAX 10 BACKSPACE DELETES",
        row_x + 40, slots_y + slot_height + 16,
        scale=2, shade="dark",
    )

    button_width = 200
    button_height = 50
    button_gap = 20

    buttons_x = (
        renderer.width - (button_width * 2 + button_gap)
    ) // 2
    buttons_y = slots_y + slot_height + 70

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
                button_x + 4, buttons_y + 4,
                button_width - 8, button_height - 8,
                BACKGROUND_COLOR,
            )

        renderer.draw_sprite_text(
            label, button_x + 70, buttons_y + 14,
            scale=3,
            shade="light" if selected else "dark",
        )
