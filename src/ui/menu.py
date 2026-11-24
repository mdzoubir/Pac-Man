"""Main menu and highscores screens drawn with the renderer."""

from src.constants import BACKGROUND_COLOR, LIGHT, WALL_COLOR
from src.ui.renderer import Renderer


def draw_main_menu(renderer: Renderer, selected_option: int) -> None:
    """Draw the main menu with its four options, one highlighted.

    Args:
        renderer: The window to draw on.
        selected_option: 0 Start, 1 Highscores, 2 Instructions, 3 Exit.
    """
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


def draw_highscores(
    renderer: Renderer,
    entries: list[tuple[str, int]],
) -> None:
    """Draw the top-10 highscores table with ranks, names and scores.

    Args:
        renderer: The window to draw on.
        entries: The (name, score) pairs, highest first.
    """
    margin = 40
    table_x = margin
    table_width = renderer.width - margin * 2
    table_y = 140
    row_height = (renderer.height - table_y - 70) // 11

    title_scale = 7
    title_width = 47 * title_scale

    renderer.draw_sprite_text(
        "HIGHSCORES",
        (renderer.width - title_width) // 2,
        30,
        scale=title_scale,
        shade="dark",
    )

    renderer.draw_rectangle(
        margin, 105,
        table_width, 6,
        WALL_COLOR,
    )

    renderer.draw_rectangle(
        table_x, table_y, table_width, row_height, WALL_COLOR
    )

    renderer.draw_sprite_text(
        "RANK", table_x + 16, table_y + 12,
        scale=2, shade="light",
    )
    renderer.draw_sprite_text(
        "NAME", table_x + 110, table_y + 12,
        scale=2, shade="light",
    )
    renderer.draw_sprite_text(
        "SCORE", table_x + 390, table_y + 12,
        scale=2, shade="light",
    )

    for index in range(10):
        row_y = table_y + (index + 1) * row_height

        if index % 2 == 0:
            renderer.draw_rectangle(
                table_x, row_y, table_width, row_height, LIGHT,
            )

        if index < len(entries):
            name, score = entries[index]
            score_text = f"{score:05d}"
        else:
            name = "----------"
            score_text = "-----"

        renderer.draw_sprite_text(
            f"{index + 1:02d}", table_x + 16, row_y + 12,
            scale=2, shade="dark",
        )
        renderer.draw_sprite_text(
            name, table_x + 110, row_y + 12,
            scale=2, shade="dark",
        )
        renderer.draw_sprite_text(
            score_text, table_x + 390, row_y + 12,
            scale=2, shade="dark",
        )

    renderer.draw_sprite_text(
        "ESC BACK TO MENU",
        table_x, table_y + 11 * row_height + 30,
        scale=2, shade="dark",
    )
