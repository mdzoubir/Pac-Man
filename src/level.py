from typing import Dict, Any
from src.grid import Grid


class Level:
    def __init__(self, grid: Grid, config: Dict[str, Any]) -> None:
        self.grid = grid
        self.points_per_pacgum = config["points_per_pacgum"]
        self.points_per_super_pacgum = config["points_per_super_pacgum"]
        self.points_per_ghost = config["points_per_ghost"]
        self.corners = self.grid.corners()
        self.player_start = self.grid.center()
        self.pacgums = set()
        self.super_pacgums = set(self.corners)
        self.player = []

        # cheat mode
        self.invincible = False
        self.ghosts_frozen = False
        self.speed_boost = False
