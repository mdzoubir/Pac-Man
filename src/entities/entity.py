"""Base class shared by the player and the ghosts."""

from __future__ import annotations

from src.constants import Direction
from src.level import Grid


class Entity:
    """Something that occupies a grid tile and moves between tiles."""

    def __init__(self, x: int, y: int, speed: float) -> None:
        """Place the entity at tile (x, y) with the given speed."""
        self.x = x
        self.y = y
        self.speed = speed
        self.direction: Direction = Direction.NONE

    def can_move(self, grid: Grid, direction: Direction) -> bool:
        """Return True if the entity may step in `direction`."""
        return not grid.is_wall(self.x + direction.dx,
                                self.y + direction.dy)

    def step(self, grid: Grid) -> None:
        """Advance one tile in the current direction if possible."""
        raise NotImplementedError

    def update(self, grid: Grid, dt: float) -> None:
        """Advance the entity by `dt` seconds."""
        raise NotImplementedError
