from src.ui.renderer import Renderer
from src.constants import LIGHT, WALL_COLOR


def draw_pause_menu(renderer: Renderer, selected_option: int) -> None:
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
        main_menu_sprite, option_x, main_menu_y, option_width, option_height)
