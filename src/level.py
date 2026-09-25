"""One level being played: the maze, the dots and the player."""

from typing import Any, Dict, Optional, Set, Tuple
from src.grid import Grid
from src.ui.renderer import Renderer
from src.ui.maze_view import MazeView


class Level:
    """A maze with its pacgums, super-pacgums and player."""

    def __init__(self, grid: Grid, config: Dict[str, Any]) -> None:
        """Store the maze and the points, then place the pacgums.

        Args:
            grid: The maze of this level.
            config: The config values (points per item).
        """
        self.grid = grid
        self.points_per_pacgum: int = config["points_per_pacgum"]
        self.points_per_super_pacgum: int = config["points_per_super_pacgum"]
        self.points_per_ghost: int = config["points_per_ghost"]
        self.corners = self.grid.corners()
        self.player_start = self.grid.center()
        self.pacgums: Set[Tuple[int, int]] = set()
        self.super_pacgums = set(self.corners)
        self.player = self.player_start

        # cheat mode
        self.invincible = False
        self.ghosts_frozen = False
        self.speed_boost = False

        # drawing
        self.view: Optional[MazeView] = None
        self.wanted_direction: Optional[int] = None

        self._place_items()

    def _place_items(self) -> None:
        """Put a pacgum in every open cell, except corners and centre."""
        for y in range(self.grid.height):
            for x in range(self.grid.width):
                if (
                    self.grid.is_closed(x, y) or
                    (x, y) in self.corners or
                    (x, y) == self.player_start
                ):
                    continue
                self.pacgums.add((x, y))

    def is_cleared(self) -> bool:
        """Say whether every pacgum and super-pacgum has been eaten."""
        return not (self.pacgums or self.super_pacgums)

    def eat_all(self) -> None:
        """Remove every pacgum and super-pacgum (cheat: skip level)."""
        self.pacgums.clear()
        self.super_pacgums.clear()

    def set_direction(self, direction: int) -> None:
        """Remember the direction the player wants to go.

        Args:
            direction: NORTH, EAST, SOUTH or WEST.
        """
        self.wanted_direction = direction

    def player_caught(self) -> bool:
        """Say whether a ghost caught the player since the last call."""
        return False

    def _eat(self, pos: Tuple[int, int]) -> int:
        """Eat what is on a cell.

        Args:
            pos: The cell the player is on.

        Returns:
            The points won, 0 if the cell is empty.
        """
        if pos in self.pacgums:
            self.pacgums.remove(pos)
            return self.points_per_pacgum
        if pos in self.super_pacgums:
            self.super_pacgums.remove(pos)
            return self.points_per_super_pacgum
        return 0

    def update(self, dt: float) -> int:
        """Move everything for one frame.

        Args:
            dt: Time since the last frame, in seconds.

        Returns:
            The points won during this frame.
        """
        return 0

    def draw(self, renderer: Renderer) -> None:
        """Draw the walls, the dots and the player.

        Args:
            renderer: The window to draw on.
        """
        if self.view is None:
            self.view = MazeView(self.grid, renderer)
        self.view.draw_maze()
        for (x, y) in self.pacgums:
            self.view.draw_circle_at(x, y, 0.125, (255, 255, 255))
        for (x, y) in self.super_pacgums:
            self.view.draw_circle_at(x, y, 0.3, (255, 255, 255))
        self.view.draw_circle_at(*self.player, 0.4, (255, 255, 0))
