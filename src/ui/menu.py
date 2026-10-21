from src.constants import BACKGROUND_COLOR, WALL_COLOR
from src.ui.renderer import Renderer


def draw_main_menu(renderer: Renderer, selected_option: int) -> None:
    # The menu art was drawn for an 800x600 screen. s() turns those design
    # pixels into screen pixels so the menu scales with the window.
    scale = renderer.width / 800

    def s(value: int) -> int:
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
