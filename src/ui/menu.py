from src.ui.renderer import Renderer

def draw_main_menu(renderer: Renderer, selected_option: int) -> None:
    renderer.draw_image("/Users/aimanrochd/Desktop/Common-Core/Pac-Man/design/ui/title-panel.png", 100, 40)

    menu_width = 360
    menu_height = 250
    menu_x = (renderer.width - menu_width) // 2
    menu_y = 240

    renderer.draw_rectangle(
        menu_x, menu_y, menu_width, menu_height, (15, 56, 15)
    )

    renderer.draw_rectangle(
        menu_x + 4, menu_y + 4,
        menu_width - 8, menu_height - 8,
        (155, 188, 15)
    )

    option_width = 304  # Replace with your PNG's actual width
    option_x = (renderer.width - option_width) // 2

    first_y = menu_y + 20
    row_spacing = 54

    start_y = first_y
    highscores_y = first_y + row_spacing
    instructions_y = first_y + row_spacing * 2
    exit_y = first_y + row_spacing * 3

    if selected_option == 0:
        renderer.draw_image("/Users/aimanrochd/Desktop/Common-Core/Pac-Man/design/ui/menu/start-game-selected.png", option_x, start_y)
    else:
        renderer.draw_image("/Users/aimanrochd/Desktop/Common-Core/Pac-Man/design/ui/menu/start-game-normal.png", option_x, start_y)
    if selected_option == 1:
        renderer.draw_image("/Users/aimanrochd/Desktop/Common-Core/Pac-Man/design/ui/menu/highscores-selected.png", option_x, highscores_y)
    else:
        renderer.draw_image("/Users/aimanrochd/Desktop/Common-Core/Pac-Man/design/ui/menu/highscores-normal.png", option_x, highscores_y)
    if selected_option == 2:
        renderer.draw_image("/Users/aimanrochd/Desktop/Common-Core/Pac-Man/design/ui/menu/instructions-selected.png", option_x, instructions_y)
    else:
        renderer.draw_image("/Users/aimanrochd/Desktop/Common-Core/Pac-Man/design/ui/menu/instructions-normal.png", option_x, instructions_y)
    if selected_option == 3:
        renderer.draw_image("/Users/aimanrochd/Desktop/Common-Core/Pac-Man/design/ui/menu/exit-selected.png", option_x, exit_y)
    else:
        renderer.draw_image("/Users/aimanrochd/Desktop/Common-Core/Pac-Man/design/ui/menu/exit-normal.png", option_x, exit_y)
    hint_x = 12
    hint_y = renderer.height - 26

    renderer.draw_image("/Users/aimanrochd/Desktop/Common-Core/Pac-Man/design/ui/menu-hint.png", hint_x, hint_y)
