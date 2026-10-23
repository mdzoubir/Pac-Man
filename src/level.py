"""One level being played: the maze, the dots and the player."""

import random
from typing import Any, Dict, List, Optional, Set
from src.constants import (
    GHOST_SIZE, GHOST_SPEED, INVINCIBLE_TIME, PACGUM_SIZE, PLAYER_SIZE,
    PLAYER_SPEED, RUN_AWAY_DURATION, SUPER_PACGUM_SIZE, Position)
from src.entities.ghost import Ghost
from src.grid import Grid
from src.ui.renderer import Renderer
from src.ui.maze_view import MazeView
from src.entities.player import Player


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
        # cheat mode
        self.invincible = False
        self.ghosts_frozen = False
        self.speed_boost = False

        # drawing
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
        self.player.wanted = direction

    def player_caught(self) -> bool:
        """True once after a life is lost."""
        cuaght = self.lost_life
        self.lost_life = False
        return cuaght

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
            self.frightened_timer = RUN_AWAY_DURATION
            for ghost in self.ghosts:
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
            self.frightened_timer = max(0, self.frightened_timer - dt)
            if self.frightened_timer == 0:
                for g in self.ghosts:
                    g.state = "chase"
        point = 0
        for cell in self.player.move(dt, self.grid):
            point += self._eat(cell)

        for ghost in self.ghosts:
            ghost.target = (self.player.x, self.player.y)
            ghost.move(dt, self.grid)

        # if the player caught
        caught = any(
            ghost.x == self.player.x and ghost.y == self.player.y
            for ghost in self.ghosts
        )
        if caught and self.invincible_timer == 0 and not self.invincible:
            self.lost_life = True
            self.player.respawn(self.grid)
            self.invincible_timer = INVINCIBLE_TIME

        return point

    def draw(self, renderer: Renderer) -> None:
        """Draw the walls, the dots and the player.

        Args:
            renderer: The window to draw on.
        """
        if self.view is None:
            self.view = MazeView(self.grid, renderer)
        self.view.draw_maze()
        self.view.draw_hud()
        for (x, y) in self.pacgums:
            self.view.draw_sprite_at(x, y, "pacgum@4x.png", PACGUM_SIZE)
        for (x, y) in self.super_pacgums:
            self.view.draw_sprite_at(
                x, y, "super_pacgum@4x.png", SUPER_PACGUM_SIZE)
        self.view.draw_sprite_at(
            self.player.x, self.player.y, "pacman.png", PLAYER_SIZE)
        colors = ["blinky", "pinky", "inky", "clyde"]
        for ghost in self.ghosts:
            name = f"ghost_{colors[ghost.ghost_id]}_right_a@4x.png"
            self.view.draw_sprite_at(ghost.x, ghost.y, name, GHOST_SIZE)
