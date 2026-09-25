"""Turn maze cells into pixels and draw them.

This is the only place where a cell becomes a pixel. The grid works in
cells, the renderer works in pixels, and this class sits between them.

The cell size and the two offsets are worked out once, when the level is
built, so that nothing has to be recalculated on every frame.
"""

from typing import Tuple
from src.constants import Color, WALL_COLOR, NORTH, EAST, SOUTH, WEST
from src.grid import Grid
from src.ui.renderer import Renderer

# A point on the screen, as (x, y) in pixels.
Pixel = Tuple[int, int]


class MazeView:
    """Draws a maze and the round shapes that live on it."""

    def __init__(
        self, grid: Grid, renderer: Renderer, hud_height: int = 40
    ) -> None:
        """Work out the cell size and where the maze starts on screen.

        The cell size is the smaller of the two possible sizes, so the
        maze never goes out of the window. The space left over is split in
        two, which puts the maze in the middle of the window.

        Args:
            grid: The maze to draw.
            renderer: The window to draw on.
            hud_height: Height in pixels of the bar kept for the score.

        Raises:
            ValueError: If the maze has no cell at all.
        """
        if grid.width == 0 or grid.height == 0:
            raise ValueError("the maze is empty")
        self.grid = grid
        self.renderer = renderer
        self.cell_size = max(1, min(
            self.renderer.width // self.grid.width,
            (self.renderer.height - hud_height) // self.grid.height
        ))
        self.offset_x = (
            self.renderer.width - (self.cell_size * self.grid.width)
        ) // 2
        self.offset_y = (
            self.renderer.height - hud_height -
            (self.cell_size * self.grid.height)
        ) // 2

    def _cell_to_pixel(self, x: int, y: int) -> Pixel:
        """Give the top left pixel of a cell.

        This is what the rectangles need, since a rectangle is drawn from
        its top left corner.

        Args:
            x: Column of the cell.
            y: Row of the cell.

        Returns:
            The pixel of the top left corner of the cell.
        """
        return (self.offset_x + x * self.cell_size,
                self.offset_y + y * self.cell_size)

    def _cell_to_centre(self, x: int, y: int) -> Pixel:
        """Give the pixel in the middle of a cell.

        This is what the circles need, since a circle is drawn from its
        centre. Without the half cell, every circle would sit up and to
        the left of its real place.

        Args:
            x: Column of the cell.
            y: Row of the cell.

        Returns:
            The pixel in the middle of the cell.
        """
        px, py = self._cell_to_pixel(x, y)
        return (px + self.cell_size // 2, py + self.cell_size // 2)

    def draw_maze(self) -> None:
        """Draw every wall of the maze.

        Each wall is a thin rectangle along one side of a cell. Only the
        north and west walls are drawn for every cell: the south and east
        walls are the north and west walls of the next cell, so they are
        drawn with it. The last row and column add the outer border. The
        cells of the "42" pattern are filled completely.
        """
        size = self.cell_size
        thick = max(1, size // 8)
        for y in range(self.grid.height):
            for x in range(self.grid.width):
                px, py = self._cell_to_pixel(x, y)
                if self.grid.is_closed(x, y):
                    self.renderer.draw_rectangle(
                        px, py, size, size, WALL_COLOR)
                    continue
                if self.grid.has_wall(x, y, NORTH):
                    self.renderer.draw_rectangle(
                        px, py, size + thick, thick, WALL_COLOR)
                if self.grid.has_wall(x, y, WEST):
                    self.renderer.draw_rectangle(
                        px, py, thick, size + thick, WALL_COLOR)
                if y == self.grid.height - 1 and self.grid.has_wall(
                        x, y, SOUTH):
                    self.renderer.draw_rectangle(
                        px, py + size, size + thick, thick, WALL_COLOR)
                if x == self.grid.width - 1 and self.grid.has_wall(
                        x, y, EAST):
                    self.renderer.draw_rectangle(
                        px + size, py, thick, size + thick, WALL_COLOR)

    def draw_circle_at(
        self, x: int, y: int, radius_ratio: float, color: Color
    ) -> None:
        """Draw a circle in the middle of a cell.

        The same method draws the player, the ghosts and the dots. The
        size is given as a part of a cell and not in pixels, so that
        everything stays the right size when the maze is bigger or
        smaller.

        Args:
            x: Column of the cell.
            y: Row of the cell.
            radius_ratio: Size of the circle as a part of a cell, for
                example 0.4 for the player and 0.125 for a small dot.
            color: Colour of the circle as (red, green, blue).
        """
        cx, cy = self._cell_to_centre(x, y)
        radius = max(1, int(self.cell_size * radius_ratio))
        self.renderer.draw_circle(cx, cy, radius, color)
