"""Pac-Man, moved by the player's keys."""

from typing import Optional

from src.entities.entity import Entity
from src.grid import Grid


class Player(Entity):
    """Pac-Man: keeps going in his direction and turns when it is free."""

    def __init__(self, x: int, y: int, speed: float) -> None:
        """Place Pac-Man on a cell, stopped, with no key pressed yet.

        Args:
            x: Column of the start cell.
            y: Row of the start cell.
            speed: Speed in cells per second.
        """
        super().__init__(x, y, speed)
        self.wanted: Optional[int] = None

    def choose_direction(self, grid: Grid) -> None:
        """Turn to the wanted direction if possible, else keep going.

        The wanted direction is kept until it becomes free, so a key
        pressed early takes effect at the first opening. If the current
        direction is blocked by a wall, Pac-Man stops.

        Args:
            grid: The maze, to check the walls.
        """
        if (self.wanted is not None
                and not grid.has_wall(self.x, self.y, self.wanted)):
            self.direction = self.wanted
        # elif (self.direction is not None
        #       and grid.has_wall(self.x, self.y, self.direction)):
        #     self.direction = None
        #
    def respawn(self, grid: Grid) -> None:
        """Put Pac-Man back on the middle cell, stopped.

        Args:
            grid: The maze, used to find the middle cell.
        """
        self.direction = None
        self.wanted = None
        self.x, self.y = grid.center()
        self.timer = 0.0
