"""Turn maze cells into pixels and draw them.

This is the only place where a cell becomes a pixel. The grid works in
cells, the renderer works in pixels, and this class sits between them.

The cell size and the two offsets are worked out once, when the level is
built, so that nothing has to be recalculated on every frame.
"""

from typing import Tuple

from src.constants import WALL_COLOR, NORTH, WEST, HUD_HEIGHT, MAZE_PADDING
from src.grid import Grid
from src.ui.renderer import Renderer

# A point on the screen, as (x, y) in pixels.
Pixel = Tuple[int, int]


class MazeView:
    """Draws a maze and the shapes that live on it."""

    def __init__(
        self, grid: Grid, renderer: Renderer
    ) -> None:
        """Work out the cell size and where the maze starts on screen.

        The cell size is the smaller of the two possible sizes, so the
        maze never goes out of the window. The space left over is split in
        two, which puts the maze in the middle of the window.

        Args:
            grid: The maze to draw.
            renderer: The window to draw on.

        Raises:
            ValueError: If the maze has no cell at all.
        """
        if grid.width == 0 or grid.height == 0:
            raise ValueError("the maze is empty")
        self.grid = grid
        self.renderer = renderer
        pad = MAZE_PADDING
        self.cell_size = max(1, min(
            (self.renderer.width - 2 * pad) // self.grid.width,
            (self.renderer.height - HUD_HEIGHT - 2 * pad) // self.grid.height
        ))
        maze_w = self.cell_size * self.grid.width
        maze_h = self.cell_size * self.grid.height
        # Centre the maze in the space above the HUD, leaving a green
        # margin on the top, left and right.
        self.offset_x = (self.renderer.width - maze_w) // 2
        self.offset_y = (self.renderer.height - HUD_HEIGHT - maze_h) // 2

    def _cell_to_pixel(self, x: int, y: int) -> Pixel:
        """Give the top left pixel of a cell.

        This is what the rectangles need, since a rectangle is drawn from
        its top left corner.:

        Args:
            x: Column of the cell.
            y: Row of the cell.

        Returns:
            The pixel of the top left corner of the cell.
        """
        return (self.offset_x + x * self.cell_size,
                self.offset_y + y * self.cell_size)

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
                if y == self.grid.height - 1:
                    self.renderer.draw_rectangle(
                        px, py + size, size + thick, thick, WALL_COLOR)
                if x == self.grid.width - 1:
                    self.renderer.draw_rectangle(
                        px + size, py, thick, size + thick, WALL_COLOR)

    def draw_sprite_at(
        self, x: float, y: float, name: str, size_ratio: float
    ) -> None:
        """Draw a sprite centred on a cell position.

        The position may be fractional, so a moving sprite slides
        smoothly between cells instead of jumping. The size is a part of
        a cell, so sprites keep the right size at any maze size.

        Args:
            x: Column of the cell (may be fractional while moving).
            y: Row of the cell (may be fractional while moving).
            name: Sprite file name, with extension, e.g. "pacgum.png".
            size_ratio: Size of the sprite as a part of a cell.
        """
        half = self.cell_size / 2
        cx = round(self.offset_x + x * self.cell_size + half)
        cy = round(self.offset_y + y * self.cell_size + half)
        size = max(1, int(self.cell_size * size_ratio))
        self.renderer.draw_image(name, cx, cy, size)
