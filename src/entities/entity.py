"""Base class for everything that moves in the maze (player and ghosts)."""

from typing import List, Optional, Tuple

from src.constants import MOVES, Position
from src.grid import Grid


class Entity:
    """Something that moves from cell to cell through the maze.

    The entity is always exactly on a cell. It has a small clock: when
    the clock reaches 1 / speed seconds, the entity takes one step and
    the clock starts again from 0.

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
        # The cell the entity is sliding out of, for smooth drawing only.
        self.prev_x = x
        self.prev_y = y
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

    def move(self, dt: float, grid: Grid) -> List[Position]:
        """Take one step when it is time to.

        Args:
            dt: Time since the last frame, in seconds.
            grid: The maze, to check the walls.

        Returns:
            The new cell in a list if a step was taken, so the level
            knows where to eat. An empty list otherwise.
        """
        self.timer += dt
        step_duration = 1.0 / self.speed
        if self.timer < step_duration:
            return []
        self.timer -= step_duration
        # Remember where we are; if a step happens the sprite slides from
        # here. If the step is blocked, prev stays equal to the cell.
        self.prev_x, self.prev_y = self.x, self.y

        self.choose_direction(grid)
        if self.direction is None:
            return []
        if grid.has_wall(self.x, self.y, self.direction):
            return []

        dx, dy = MOVES[self.direction]
        self.x += dx
        self.y += dy
        return [(self.x, self.y)]

    def render_position(self) -> Tuple[float, float]:
        """Give the smooth (possibly fractional) position for drawing.

        The logic stays on whole cells; this only interpolates between
        the previous cell and the current one using the step clock, so a
        moving sprite slides instead of jumping.

        Returns:
            The (x, y) cell position to draw at, as floats.
        """
        fraction = min(1.0, self.timer * self.speed)
        rx = self.prev_x + (self.x - self.prev_x) * fraction
        ry = self.prev_y + (self.y - self.prev_y) * fraction
        return (rx, ry)
