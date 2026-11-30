"""One level being played: the maze, the dots and the player."""

import random
from typing import Any, Dict, List, Optional, Set
from src.constants import (
    CATCH_RADIUS, GHOST_SIZE, GHOST_SPEED, INVINCIBLE_TIME, PACGUM_SIZE,
    PLAYER_SIZE, PLAYER_SPEED, SUPER_PACGUM_SIZE, Position)
from src.entities.ghost import Ghost
from src.grid import Grid
from src.ui.renderer import Renderer
from src.ui.maze_view import MazeView
from src.entities.player import Player

GHOST_COLORS = ["blinky", "pinky", "inky", "clyde"]


class Level:
    """A maze with its pacgums, super-pacgums and player."""

    def __init__(self, grid: Grid, config: Dict[str, Any]) -> None:
        """Store the maze and the points, then place the pacgums.

        Args:
            grid: The maze of this level.
            config: The config values (number of pacgums, points per
                item).
        """
        self.grid = grid
        self.points_per_pacgum: int = config["points_per_pacgum"]
        self.points_per_super_pacgum: int = config["points_per_super_pacgum"]
        self.points_per_ghost: int = config["points_per_ghost"]
        self.pacgum_count: int = config["pacgum"]
        self.frightened_duration: float = config["super_pacgum_duration"]
        self.ghost_respawn_delay: float = config["ghost_respawn_delay"]
        self.corners = self.grid.corners()
        self.player_start = self.grid.center()
        self.pacgums: Set[Position] = set()
        self.super_pacgums = set(self.corners)
        self.player = Player(*self.player_start, PLAYER_SPEED)
        self.ghosts = [
            Ghost(i, cx, cy, GHOST_SPEED, "chase", self.player_start)
            for i, (cx, cy) in enumerate(self.corners)
        ]
        self.invincible_timer = 0.0
        self.lost_life = False

        self.frightened_timer = 0.0
        self.invincible = False

        self.view: Optional[MazeView] = None

        self._place_items()

    def _place_items(self) -> None:
        """Put the pacgums on random free cells.

        A free cell is open, and is not a corner (super-pacgum) or the
        centre (player start). The config gives how many pacgums to put.
        If there are more free cells than that, the pacgums go on random
        free cells. If there are fewer, every free cell gets one.
        """
        free: List[Position] = []
        for y in range(self.grid.height):
            for x in range(self.grid.width):
                if (
                    self.grid.is_closed(x, y) or
                    (x, y) in self.corners or
                    (x, y) == self.player_start
                ):
                    continue
                free.append((x, y))

        count = min(self.pacgum_count, len(free))
        self.pacgums = set(random.sample(free, count))

    def is_cleared(self) -> bool:
        """Say whether every pacgum and super-pacgum has been eaten.

        Returns:
            True once the maze is empty.
        """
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
        self.player.wanted = direction

    def player_caught(self) -> bool:
        """Say whether a life was just lost, clearing the flag.

        Returns:
            True exactly once after the player is caught.
        """
        caught = self.lost_life
        self.lost_life = False
        return caught

    def _eat(self, pos: Position) -> int:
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
            self.frightened_timer = self.frightened_duration
            for ghost in self.ghosts:
                if ghost.state == "chase":
                    ghost.state = "frightened"
            return self.points_per_super_pacgum
        return 0

    def update(self, dt: float) -> int:
        """Move everything for one frame.

        Args:
            dt: Time since the last frame, in seconds.

        Returns:
            The points won during this frame.
        """
        self.invincible_timer = max(0.0, self.invincible_timer - dt)

        if self.frightened_timer > 0:
            self.frightened_timer = max(0.0, self.frightened_timer - dt)
            if self.frightened_timer == 0:
                for g in self.ghosts:
                    if g.state == "frightened":
                        g.state = "chase"

        points = 0
        for cell in self.player.move(dt, self.grid):
            points += self._eat(cell)

        for ghost in self.ghosts:
            points += self._update_ghost(ghost, dt)

        return points

    def _update_ghost(self, ghost: Ghost, dt: float) -> int:
        """Move one ghost and handle its contact with the player.

        Args:
            ghost: The ghost to update.
            dt: Time since the last frame, in seconds.

        Returns:
            The points won.
        """
        if ghost.state == "eaten":
            ghost.respawn_timer += dt
            if ghost.respawn_timer >= self.ghost_respawn_delay:
                # Come back edible if the power window is still running,
                # so a revived ghost is not lethal mid-energizer.
                ghost.state = ("frightened" if self.frightened_timer > 0
                               else "chase")
                ghost.respawn_timer = 0.0
            return 0

        ghost.update_target(self.player, self.grid)
        ghost.move(dt, self.grid)

        # Catch is based on the smooth (drawn) positions, so a life is
        # only lost when the sprites actually overlap, not when the
        # logical cells first line up.
        px, py = self.player.render_position()
        gx, gy = ghost.render_position()
        if (px - gx) ** 2 + (py - gy) ** 2 > CATCH_RADIUS ** 2:
            return 0

        if ghost.state == "frightened":
            ghost.x, ghost.y = ghost.home
            ghost.prev_x, ghost.prev_y = ghost.home
            ghost.respawn_timer = 0.0
            ghost.state = "eaten"
            return self.points_per_ghost

        if (ghost.state == "chase" and self.invincible_timer == 0
                and not self.invincible):
            self.lost_life = True
            self.player.respawn(self.grid)
            self.invincible_timer = INVINCIBLE_TIME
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
            self.view.draw_sprite_at(x, y, "pacgum.png", PACGUM_SIZE)
        for (x, y) in self.super_pacgums:
            self.view.draw_sprite_at(
                x, y, "super_pacgum.png", SUPER_PACGUM_SIZE)

        direction = self.player.direction if self.player.direction else 2
        px, py = self.player.render_position()
        self.view.draw_sprite_at(
            px, py, f"pacman_{direction}.png", PLAYER_SIZE)
        for ghost in self.ghosts:
            if ghost.state == "eaten":
                ghost_dir = ghost.direction if ghost.direction else 1
                dir_name = {1: "up", 2: "right", 4: "down", 8: "left"}.get(
                    ghost_dir, "up")
                name = f"ghost_eyes_{dir_name}.png"
            elif ghost.state == "frightened":
                name = "ghost_frightened_a.png"
            else:
                direction = ghost.direction if ghost.direction else 1
                name = f"ghost_{GHOST_COLORS[ghost.ghost_id]}_{direction}.png"
            gx, gy = ghost.render_position()
            self.view.draw_sprite_at(gx, gy, name, GHOST_SIZE)
