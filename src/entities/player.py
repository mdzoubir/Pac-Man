"""Pac-Man, moved by the player's keys."""

from typing import Optional

from src.entities.entity import Entity
from src.grid import Grid


class Player(Entity):
    """Pac-Man: each key press moves him exactly one cell."""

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
        """
        Turn to the wanted direction if possible, else keep going.

        Args:
            grid: The maze, to check the walls.
        """
        if (self.wanted is not None
                and not grid.has_wall(self.x, self.y, self.wanted)):
            self.direction = self.wanted
        else:
            self.direction = None
        self.wanted = None
