"""Play a level on a test maze: arrows or WASD to move.

Run it from the project root with:  python3 -m tests.try_level
Close the window to stop. The score is printed in the terminal.
"""

from src.constants import KEY_TO_DIRECTION
from src.grid import Grid
from src.level import Level
from src.ui.renderer import Renderer
from tests.fake_maze import REAL_MAZE

CONFIG = {
    "points_per_pacgum": 10,
    "points_per_super_pacgum": 50,
    "points_per_ghost": 200,
    "pacgum": 150,
    "super_pacgum_duration": 7,
    "ghost_respawn_delay": 5,
}


def main() -> None:
    """Run the level until the window is closed or every dot is eaten."""
    renderer = Renderer()
    level = Level(Grid(REAL_MAZE), CONFIG)
    score = 0

    running = True
    while running:
        for key in renderer.get_keys():
            if key == "quit":
                running = False
            elif key in KEY_TO_DIRECTION:
                level.set_direction(KEY_TO_DIRECTION[key])

        points = level.update(1 / 60)
        if points > 0:
            score += points
            print("score:", score)
        if level.is_cleared():
            print("level cleared!")
            running = False

        renderer.clear_screen()
        level.draw(renderer)
        renderer.show_frame()

    renderer.close()


if __name__ == "__main__":
    main()
