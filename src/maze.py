"""Adapt the assigned external maze generator to the game grid."""

import random

from mazegenerator import MazeGenerator

from src.grid import Grid


class Maze:
    """Adapt the assigned maze generator to a validated game grid."""

    def generate(self, width: int, height: int, seed: int | None) -> Grid:
        """Generate a non-perfect maze; None selects a fresh random seed.

        Args:
            width: Maze width in cells.
            height: Maze height in cells.
            seed: A fixed seed, or None for a random maze.

        Returns:
            The generated maze as a Grid.

        Raises:
            Exception: If the generator fails or returns an invalid maze.
        """
        if type(width) is not int or not 14 <= width <= 50:
            raise ValueError("Maze width must be an integer between 14 and 50")
        if type(height) is not int or not 10 <= height <= 50:
            raise ValueError(
                "Maze height must be an integer between 10 and 50")

        generator_seed = random.randint(1, 2**31) if seed is None else seed
        try:
            cells = MazeGenerator(
                size=(width, height), perfect=False, seed=generator_seed,
            ).maze
        except Exception as error:
            raise Exception(f"Cannot generate maze: {error}")

        if not isinstance(cells, list) or len(cells) != height:
            raise Exception("Generator returned an invalid maze height")
        for row in cells:
            if not isinstance(row, list) or len(row) != width:
                raise Exception("Generator returned an invalid maze width")
            if any(type(cell) is not int or not 0 <= cell <= 15
                   for cell in row):
                raise Exception("Generator returned invalid wall values")
        return Grid(cells)
