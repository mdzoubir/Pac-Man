"""The maze map, as a table of cells given by A-Maze-ing.

Each cell is the sum of its walls: 1 = North, 2 = East, 4 = South,
8 = West. A cell with all four walls (15) is part of the "42" pattern.
A cell is read as cells[y][x].
"""

from typing import List

from src.constants import MOVES, Position


class Grid:
    """A maze made of cells with walls on their sides."""

    def __init__(self, cells: List[List[int]]) -> None:
        """Store the table of cells and its size."""
        self.cells = cells
        self.height = len(cells)
        self.width = len(cells[0])

    def _in_bounds(self, x: int, y: int) -> bool:
        """Say whether a position in inside the maze."""
        return 0 <= x < self.width and 0 <= y < self.height

    def has_wall(self, x: int, y: int, wall: int) -> bool:
        """Say whether a cell has a wall on one side (outside is a wall)."""
        if not self._in_bounds(x, y):
            return True
        return (self.cells[y][x] & wall) != 0

    def is_closed(self, x: int, y: int) -> bool:
        """Say whether a cell has all four walls (the "42" pattern)."""
        return self._in_bounds(x, y) and self.cells[y][x] == 15

    def neighbours(self, x: int, y: int) -> List[Position]:
        """Give the cells that can be reached in one step."""
        result = []
        for wall, (dx, dy) in MOVES.items():
            if not self.has_wall(x, y, wall):
                result.append((x + dx, y + dy))
        return result

    def corners(self) -> List[Position]:
        """Give the four corners, for the ghosts and super-pacgums."""
        return [
            (0, 0),
            (self.width - 1, 0),
            (0, self.height - 1),
            (self.width - 1, self.height - 1)
        ]

    def center(self) -> Position:
        """Give the middle cell, where the player starts."""
        candidates = []
        distances = []
        center_x, center_y = self.width // 2, self.height // 2
        for y in range(self.height):
            for x in range(self.width):
                if not self.is_closed(x, y):
                    candidates.append((x, y))
                    distance = (x - center_x) ** 2 + (y - center_y) ** 2
                    distances.append(distance)
        if not candidates:
            raise ValueError("All cells are closed")
        return candidates[distances.index(min(distances))]
