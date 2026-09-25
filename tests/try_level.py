"""Open a window and draw a level on the fake maze.

Run it from the project root with:  python3 -m tests.try_level
Close the window to stop.
"""

from src.grid import Grid
from src.level import Level
from src.ui.renderer import Renderer
from tests.fake_maze import FAKE_MAZE

CONFIG = {
    "points_per_pacgum": 10,
    "points_per_super_pacgum": 50,
    "points_per_ghost": 200,
    "pacgum": 42,
}


def main() -> None:
    """Draw the level every frame until the window is closed."""
    renderer = Renderer(800, 600)
    level = Level(Grid(FAKE_MAZE), CONFIG)

    running = True
    while running:
        if "quit" in renderer.get_keys():
            running = False
        renderer.clear_screen()
        level.draw(renderer)
        renderer.show_frame()

    renderer.close()


if __name__ == "__main__":
    main()
