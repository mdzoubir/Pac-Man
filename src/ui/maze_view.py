"""Turn maze squares into pixels and draw them.

This is the only place where a square becomes a pixel. The grid works in
squares, the renderer works in pixels, and this class sits between them.

The square size and the two offsets are worked out once, when the level is
built, so that nothing has to be recalculated on every frame.
"""

from typing import Tuple
from src.grid import Grid
from src.ui.renderer import Renderer

Position = Tuple[int, int]


class MazeView:
    """Draws a maze and the round shapes that live on it."""

    def __init__(
        self, grid: Grid, renderer: Renderer, hud_height: int = 40
    ) -> None:
        """Work out the square size and where the maze starts on screen.

        The square size is the smaller of the two possible sizes, so the
        maze never goes out of the window. The space left over is split in
        two, which puts the maze in the middle of the window.

        Args:
            grid: The maze to draw.
            renderer: The window to draw on.
            hud_height: Height in pixels of the bar kept for the score.

        Raises:
            ValueError: If the maze has no square at all.
        """
        if grid.width == 0 or grid.height == 0:
            raise ValueError("the maze is empty")
        self.grid = grid
        self.renderer = renderer
        self.tile_size = max(1, min(
            self.renderer.width // self.grid.width,
            (self.renderer.height - hud_height) // self.grid.height
        ))
        self.offset_x = (
            self.renderer.width - (self.tile_size * self.grid.width)
        ) // 2
        self.offset_y = (
            self.renderer.height - hud_height -
            (self.tile_size * self.grid.height)
        ) // 2

    def _tile_to_pixel(self, x: int, y: int) -> Position:
        """Give the top left pixel of a square.

        This is what the rectangles need, since a rectangle is drawn from
        its top left corner.

        Args:
            x: Column of the square.
            y: Row of the square.

        Returns:
            The pixel of the top left corner of the square.
        """
        return (self.offset_x + x * self.tile_size,
                self.offset_y + y * self.tile_size)

    def _tile_to_centre(self, x: int, y: int) -> Position:
        """Give the pixel in the middle of a square.

        This is what the circles need, since a circle is drawn from its
        centre. Without the half square, every circle would sit up and to
        the left of its real place.

        Args:
            x: Column of the square.
            y: Row of the square.

        Returns:
            The pixel in the middle of the square.
        """
        px, py = self._tile_to_pixel(x, y)
        return (px + self.tile_size // 2, py + self.tile_size // 2)

    def draw_maze(self) -> None:
        """Draw every wall of the maze.

        The corridors are not drawn: the screen is already black after
        clear_screen, so drawing only the walls is half the work.
        """
        for x in range(self.grid.width):
            for y in range(self.grid.height):
                if self.grid.is_wall(x, y):
                    px, py = self._tile_to_pixel(x, y)
                    self.renderer.draw_rectangle(
                        px, py, self.tile_size, self.tile_size
                    )

    def draw_circle_at(
        self, x: int, y: int, radius_ratio: float,
        color: Tuple[int, int, int]
    ) -> None:
        """Draw a circle in the middle of a square.

        The same method draws the player, the ghosts and the dots. The
        size is given as a part of a square and not in pixels, so that
        everything stays the right size when the maze is bigger or
        smaller.

        Args:
            x: Column of the square.
            y: Row of the square.
            radius_ratio: Size of the circle as a part of a square, for
                example 0.4 for the player and 0.125 for a small dot.
            color: Colour of the circle as (red, green, blue).
        """
        cx, cy = self._tile_to_centre(x, y)
        radius = max(1, int(self.tile_size * radius_ratio))
        self.renderer.draw_circle(cx, cy, radius, color)
