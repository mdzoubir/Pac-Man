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

# A realistic 21 x 15 maze, like A-Maze-ing gives with PERFECT=False:
# the "42" pattern in closed cells (15) in the middle, open corners and
# centre, many loops, walls coherent between neighbours, only 3 dead ends
# (inside the "4" and the "2"). Use it until the real package is ready.
REAL_MAZE: List[List[int]] = [
    [9, 5, 3, 9, 5, 5, 3, 9, 1, 5, 5, 5, 1, 5, 5, 1, 5, 1, 1, 1, 3],
    [8, 3, 12, 6, 9, 3, 8, 6, 12, 1, 1, 5, 4, 5, 3, 12, 5, 6, 10, 12, 2],
    [10, 12, 5, 5, 6, 10, 12, 1, 3, 10, 10, 9, 5, 3, 10, 9, 1, 5, 4, 3, 10],
    [10, 9, 3, 9, 5, 2, 9, 6, 10, 10, 8, 6, 9, 2, 12, 6, 10, 9, 5, 4, 6],
    [10, 10, 10, 8, 3, 8, 6, 9, 4, 2, 12, 1, 6, 12, 5, 3, 8, 2, 9, 5, 3],
    [12, 6, 10, 10, 10, 10, 15, 10, 15, 10, 9, 6, 15, 15, 15, 12, 6, 12, 2,
     9, 2],
    [9, 3, 10, 10, 12, 2, 15, 14, 15, 8, 6, 9, 5, 7, 15, 9, 1, 3, 10, 10,
     10],
    [10, 12, 6, 8, 5, 6, 15, 15, 15, 8, 5, 2, 15, 15, 15, 8, 6, 10, 10, 12,
     2],
    [12, 3, 9, 6, 9, 1, 5, 3, 15, 10, 9, 2, 15, 13, 5, 0, 3, 12, 6, 9, 6],
    [9, 6, 12, 5, 2, 10, 9, 6, 15, 8, 6, 10, 15, 15, 15, 10, 10, 9, 3, 8,
     3],
    [12, 3, 9, 5, 6, 10, 12, 5, 3, 12, 5, 2, 9, 5, 1, 4, 4, 6, 10, 10, 10],
    [9, 6, 10, 9, 5, 2, 9, 3, 8, 5, 3, 10, 12, 3, 10, 9, 5, 1, 6, 8, 2],
    [10, 9, 6, 10, 9, 6, 10, 10, 12, 1, 6, 10, 9, 6, 10, 12, 3, 12, 1, 6,
     10],
    [10, 12, 5, 6, 12, 5, 6, 10, 9, 4, 3, 12, 6, 9, 0, 3, 12, 3, 12, 5, 2],
    [12, 5, 5, 5, 5, 5, 5, 4, 4, 5, 4, 5, 5, 4, 6, 12, 5, 4, 5, 5, 6],
]
