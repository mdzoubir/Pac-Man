"""Autonomous ghosts."""

from __future__ import annotations

from src.constants import GhostState
from src.entities.entity import Entity
from src.level import Grid, Position


class Ghost(Entity):
    """A ghost that chases the player, flees when edible, and respawns."""

    def __init__(self, x: int, y: int, speed: float,
                 corner: Position, personality: int) -> None:
        """Create a ghost.

        Args:
            x: Starting tile column.
            y: Starting tile row.
            speed: Tiles per second.
            corner: The corner this ghost returns to when eaten.
            personality: 0-3, selects the targeting behaviour.
        """
        super().__init__(x, y, speed)
        self.corner = corner
        self.personality = personality
        self.state: GhostState = GhostState.CHASE
        self.respawn_at: float = 0.0

    def choose_target(self, player_pos: Position,
                      player_dir_offset: Position) -> Position:
        """Return the tile this ghost is currently heading for.

        Each personality targets differently so the four ghosts do not
        collapse into a single moving blob.
        """
        raise NotImplementedError

    def next_step(self, grid: Grid, target: Position) -> Position:
        """Return the neighbouring tile that best approaches `target`."""
        raise NotImplementedError

    def update(self, grid: Grid, dt: float) -> None:
        """Advance the ghost according to its current state."""
        raise NotImplementedError

    def frighten(self, until: float) -> None:
        """Make the ghost edible until the given timestamp."""
        raise NotImplementedError

    def get_eaten(self, respawn_at: float) -> None:
        """Mark the ghost as eaten and schedule its respawn."""
        raise NotImplementedError
