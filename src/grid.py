"""The maze map.

The grid is a table of squares. Each square is a wall or a corridor.
Positions are given as (x, y): x is the column, y is the row. The table
itself is a list of rows, so a square is read as tiles[y][x].
"""

from typing import List, Tuple

Position = Tuple[int, int]
WALL = 1
CORRIDOR = 0


class Grid:
    """A maze made of walls and corridors.

    Answers questions about the map: whether a square is a wall, which
    squares are free next to a given one, where the middle is, and where
    the four corners are.
    """

    def __init__(self, tiles: List[List[int]]) -> None:
        """Build the grid from a table of squares.

        Args:
            tiles: A list of rows. Each value is WALL or CORRIDOR.
        """
        self.tiles = tiles
        self.height = len(tiles)
        self.width = len(tiles[0]) if tiles else 0

    def is_wall(self, x: int, y: int) -> bool:
        """Say whether a square is a wall.

        A square outside the map is always a wall, so the callers never
        have to check the borders themselves.

        Args:
            x: Column of the square.
            y: Row of the square.

        Returns:
            True if the square is a wall or outside the map.
        """
        if x < 0 or x > self.width - 1:
            return True
        if y < 0 or y > self.height - 1:
            return True
        return self.tiles[y][x] == WALL

    def neighbours(self, x: int, y: int) -> List[Position]:
        """Give the free squares directly next to a square.

        Only the four directions are looked at: up, down, right, left.

        Args:
            x: Column of the square.
            y: Row of the square.

        Returns:
            The positions of the free squares around (x, y). The list is
            empty when the square is closed or outside the map.
        """
        free = []
        if not self.is_wall(x, y - 1):
            free.append((x, y - 1))
        if not self.is_wall(x, y + 1):
            free.append((x, y + 1))
        if not self.is_wall(x + 1, y):
            free.append((x + 1, y))
        if not self.is_wall(x - 1, y):
            free.append((x - 1, y))
        return free

    def _nearest_free(self, x: int, y: int) -> Position:
        """Find the closest free square to a given square.

        The search starts on the square itself, then looks at the squares
        one step away, then two steps away, and so on. The first free
        square found is the closest one.

        Args:
            x: Column where the search starts.
            y: Row where the search starts.

        Returns:
            The position of the closest free square.

        Raises:
            ValueError: If the maze has no free square at all.
        """
        limit = max(self.width, self.height)
        for d in range(limit + 1):
            for dy in range(-d, d + 1):
                for dx in range(-d, d + 1):
                    if not self.is_wall(x + dx, y + dy):
                        return (x + dx, y + dy)
        raise ValueError("the maze has no free square")

    def centre(self) -> Position:
        """Give the starting square of the player.

        The middle of the maze is often a wall, so the closest free
        square to the middle is returned instead.

        Returns:
            The position where the player starts and respawns.

        Raises:
            ValueError: If the maze has no free square at all.
        """
        return self._nearest_free(self.width // 2, self.height // 2)

    def corners(self) -> List[Position]:
        """Give the four starting squares of the ghosts.

        The corners of the maze are almost always walls, so the closest
        free square to each corner is returned instead.

        Returns:
            Four positions, in this order: top left, top right, bottom
            left, bottom right.

        Raises:
            ValueError: If the maze has no free square at all.
        """
        return [
            self._nearest_free(0, 0),
            self._nearest_free(self.width - 1, 0),
            self._nearest_free(0, self.height - 1),
            self._nearest_free(self.width - 1, self.height - 1)
        ]
