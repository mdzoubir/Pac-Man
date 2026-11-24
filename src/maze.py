"""Adapt the assigned external maze generator to the game grid."""

from random import SystemRandom

from mazegenerator import MazeGenerator

from src.grid import Grid

# TODO: why this class and why just not use randint
class MazeError(Exception):
    """Report a generator failure without exposing its implementation."""


def generate_maze(width: int, height: int, seed: int | None) -> Grid:
    """Generate a non-perfect maze; None selects a fresh random seed."""
    if (type(width) is not int or type(height) is not int
            or not 10 <= width <= 100 or not 10 <= height <= 100):
        raise MazeError("Maze dimensions must be integers between 10 and 100")
    if seed is not None and (type(seed) is not int or seed < 0):
        raise MazeError("Maze seed must be a non-negative integer")
    # Zero means random to this package; map configured zero to a fixed seed.
    generator_seed = (SystemRandom().randrange(1, 2**63)
                      if seed is None else max(1, seed))
    try:
        cells = MazeGenerator(
            size=(width, height), perfect=False, seed=generator_seed,
        ).maze
        if not isinstance(cells, list) or len(cells) != height:
            raise MazeError("Generator returned an invalid maze height")
        for row in cells:
            if not isinstance(row, list) or len(row) != width:
                raise MazeError("Generator returned an invalid maze width")
            if any(type(cell) is not int or not 0 <= cell <= 15
                   for cell in row):
                raise MazeError("Generator returned invalid wall values")
        return Grid(cells)
    except MazeError:
        raise
    except Exception as error:
        raise MazeError(f"Cannot generate maze: {error}") from error
