import random
from typing import Optional, Tuple

from src.constants import MOVES, OFFSET_TO_DIRECTION
from src.entities.entity import Entity
from src.entities.player import Player
from src.grid import Grid


class Ghost(Entity):
    """A ghost: chases the player, flees when edible, goes home if eaten."""

    def __init__(
            self, ghost_id: int, x: int, y: int, speed: float,
            state: str, target: Optional[Tuple[int, int]]
    ) -> None:
        """Place the ghost on its corner and set its starting state.

        Args:
            ghost_id: Which ghost (0-3); picks its sprite colour.
            x: Column of the start cell.
            y: Row of the start cell.
            speed: Speed in cells per second.
            state: "chase", "frightened" or "eaten".
            target: Cell the ghost heads to, or None.
        """
        super().__init__(x, y, speed)
        self.ghost_id = ghost_id
        self.state = state
        self.target = target
        self.home = (x, y)
        self.respawn_timer = 0.0
        self.ghost_old: Optional[Tuple[int, int]] = None

    def choose_direction(self, grid: Grid) -> None:
        """Aim toward the target, or away from it when frightened.

        Picks the open neighbour nearest the target (farthest when
        fleeing), never turning straight back unless it is the only way,
        and stores the result in self.direction.

        Args:
            grid: The maze, to find the open neighbours.
        """
        if self.target is None:
            return
        neighbours = grid.neighbours(self.x, self.y)
        if not neighbours:
            return
        if self.direction is not None:
            dx, dy = MOVES[self.direction]
            came_from = (self.x - dx, self.y - dy)
            if came_from in neighbours and len(neighbours) > 1:
                neighbours.remove(came_from)
        distances = []
        for px, py in neighbours:
            distance = ((px - self.target[0]) ** 2
                        + (py - self.target[1]) ** 2)
            distances.append(distance)
        if self.state == "frightened":
            best = neighbours[distances.index(max(distances))]
        else:
            best = neighbours[distances.index(min(distances))]
        offset = (best[0] - self.x, best[1] - self.y)
        self.direction = OFFSET_TO_DIRECTION[offset]

    def update_target(self, player: Player, grid: Grid) -> None:
        """Set the target cell according to this ghost's personality.

        Args:
            player: The player to chase or flee from.
            grid: The maze, used to clamp and pick random cells.
        """
        here = (player.x, player.y)
        if self.state == "frightened" or self.ghost_id == 0:
            self.target = here
        elif self.ghost_id == 1:
            dx, dy = MOVES[player.direction] if player.direction else (0, 0)
            self.target = (
                max(0, min(grid.width - 1, here[0] + 4 * dx)),
                max(0, min(grid.height - 1, here[1] + 4 * dy)),
            )
        elif self.ghost_id == 2:
            d = (self.x - here[0]) ** 2 + (self.y - here[1]) ** 2
            self.target = self.home if d < 64 else here
        else:
            if self.target is None or (self.x, self.y) == self.target:
                self.target = (
                    random.randrange(grid.width),
                    random.randrange(grid.height),
                )
