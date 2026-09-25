"""Base class for everything that moves in the maze (player and ghosts)."""

from typing import List, Optional, Tuple

from src.constants import MOVES
from src.grid import Grid


class Entity:
    """Something that moves from cell to cell through the maze.

    The entity is always exactly on a cell. It has a small clock: when
    the clock reaches 1 / speed seconds, the entity takes one step and
    the clock starts again from 0.

    Player and Ghost only differ in how they choose a direction, so they
    only replace choose_direction().
    """

    def __init__(self, x: int, y: int, speed: float) -> None:
        """Place the entity on a cell, stopped.

        Args:
            x: Column of the start cell.
            y: Row of the start cell.
            speed: Speed in cells per second.
        """
        self.x = x
        self.y = y
        self.speed = speed
        self.direction: Optional[int] = None
        self.timer: float = 0.0

    def choose_direction(self, grid: Grid) -> None:
        """Choose where to go next. Player and Ghost replace this.

        Called just before each step.

        Args:
            grid: The maze, to check the walls.
        """
        pass

    def move(self, dt: float, grid: Grid) -> List[Tuple[int, int]]:
        """Take one step when it is time to.

        Args:
            dt: Time since the last frame, in seconds.
            grid: The maze, to check the walls.

        Returns:
            The new cell in a list if a step was taken, so the level
            knows where to eat. An empty list otherwise.
        """
        self.timer += dt
        if self.timer < 1 / self.speed:
            return []
        self.timer = 0.0

        self.choose_direction(grid)
        if self.direction is None:
            return []
        if grid.has_wall(self.x, self.y, self.direction):
            return []

        dx, dy = MOVES[self.direction]
        self.x += dx
        self.y += dy
        return [(self.x, self.y)]
