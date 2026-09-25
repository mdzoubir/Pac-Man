"""The maze map, as a table of cells given by A-Maze-ing.

Each cell is the sum of its walls: 1 = North, 2 = East, 4 = South,
8 = West. A cell with all four walls (15) is part of the "42" pattern.
A cell is read as cells[y][x].
"""

from typing import List, Tuple

NORTH = 1
EAST = 2
SOUTH = 4
WEST = 8

MOVES = {
    NORTH: (0, -1),
    EAST: (1, 0),
    SOUTH: (0, 1),
    WEST: (-1, 0)
}


class Grid:
    """A maze made of cells with walls on their sides."""

    def __init__(self, cells: List[List[int]]) -> None:
        """Store the table of cells and its size."""
        self.cells = cells
        self.height = len(cells)
        self.width = len(cells[0])

    def has_wall(self, x: int, y: int, wall: int) -> bool:
        """Say whether a cell has a wall on one side (outside is a wall)."""
        if x < 0 or y < 0 or x >= self.width or y >= self.height:
            return True
        return self.cells[y][x] & wall != 0

    def is_closed(self, x: int, y: int) -> bool:
        """Say whether a cell has all four walls (the "42" pattern)."""
        return self.cells[y][x] == 15

    def neighbours(self, x: int, y: int) -> List[Tuple[int, int]]:
        """Give the cells that can be reached in one step."""
        result = []
        for wall, (dx, dy) in MOVES.items():
            if not self.has_wall(x, y, wall):
                result.append((x + dx, y + dy))
        return result

    def corners(self) -> List[Tuple[int, int]]:
        """Give the four corners, for the ghosts and super-pacgums."""
        return [
            (0, 0),
            (self.width - 1, 0),
            (0, self.height - 1),
            (self.width - 1, self.height - 1)
        ]

    def center(self) -> Tuple[int, int]:
        """Give the middle cell, where the player starts."""
        return (self.width // 2, self.height // 2)
