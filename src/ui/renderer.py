"""Drawing primitives.

This is the ONLY module allowed to import the graphics library. Every
function here has a direct MLX equivalent; keeping them in one file
makes that constraint auditable.
"""

from __future__ import annotations

from src.level import Grid


Color = tuple[int, int, int]


class Renderer:
    """Owns the window and exposes primitive drawing operations."""

    def __init__(self, width: int, height: int, title: str) -> None:
        """Open a window of the given size."""
        self.width = width
        self.height = height
        self.title = title

    def clear(self, color: Color) -> None:
        """Fill the whole window with `color`."""
        raise NotImplementedError

    def present(self) -> None:
        """Push the back buffer to the screen."""
        raise NotImplementedError

    def draw_rect(self, x: int, y: int, w: int, h: int,
                  color: Color) -> None:
        """Draw a filled rectangle in pixel coordinates."""
        raise NotImplementedError

    def draw_circle(self, cx: int, cy: int, radius: int,
                    color: Color) -> None:
        """Draw a filled circle in pixel coordinates."""
        raise NotImplementedError

    def draw_text(self, text: str, x: int, y: int, size: int,
                  color: Color) -> None:
        """Draw a line of text with its top-left corner at (x, y)."""
        raise NotImplementedError

    def tile_size_for(self, grid: Grid) -> int:
        """Return the pixel size of a tile so `grid` fits the window."""
        raise NotImplementedError

    def close(self) -> None:
        """Release the window and any loaded resource."""
        raise NotImplementedError
