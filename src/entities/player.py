"""The player-controlled Pac-Man."""

from __future__ import annotations

from src.constants import Direction
from src.entities.entity import Entity
from src.level import Grid


class Player(Entity):
    """Pac-Man: moves through corridors, eats pellets, loses lives."""

    def __init__(self, x: int, y: int, speed: float) -> None:
        """Create the player at tile (x, y)."""
        super().__init__(x, y, speed)
        self.next_direction: Direction = Direction.NONE
        self.powered_until: float = 0.0

    def request_direction(self, direction: Direction) -> None:
        """Buffer a turn, applied as soon as it becomes legal.

        Buffering is what makes the controls feel responsive: the
        player can press a turn slightly before reaching the junction.
        """
        raise NotImplementedError

    def update(self, grid: Grid, dt: float) -> None:
        """Apply the buffered turn if legal, then advance."""
        raise NotImplementedError

    def is_powered(self, now: float) -> bool:
        """Return True while a super-pacgum effect is active."""
        return now < self.powered_until
