"""A small hand-made maze, to work before the A-Maze-ing package is ready.

Same format as A-Maze-ing: each cell is the sum of its walls
(1 = North, 2 = East, 4 = South, 8 = West). The four 15 cells are closed,
like the "42" pattern. The corners and the centre are open, and there are
loops and no dead end, like a real PERFECT=False maze.
"""

from typing import List

FAKE_MAZE: List[List[int]] = [
    [9, 5, 1, 5, 3],
    [10, 15, 10, 15, 10],
    [8, 5, 0, 5, 2],
    [10, 15, 10, 15, 10],
    [12, 5, 4, 5, 6],
]
