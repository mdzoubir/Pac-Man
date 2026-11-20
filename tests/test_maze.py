"""Verify seed selection and generated level sizes."""

import contextlib
import io
import unittest
from unittest.mock import patch

from src.config_loader import Config
from src.game import Game
from src.maze import MazeError, generate_maze


class MazeTests(unittest.TestCase):
    """Exercise the assigned generator and the game adapter."""

    def test_fixed_and_random_seeds(self) -> None:
        """The first seed repeats, while random mazes vary at equal sizes."""
        first = generate_maze(15, 15, 42).cells
        self.assertEqual(first, generate_maze(15, 15, 42).cells)
        random_mazes = [generate_maze(15, 15, None).cells for _ in range(3)]
        self.assertTrue(any(cells != first for cells in random_mazes))
        self.assertTrue(any(cells != random_mazes[0]
                            for cells in random_mazes[1:]))

    def test_game_selects_seed_and_size(self) -> None:
        """Each level uses its dimensions; only level one uses config seed."""
        config = Config()
        with contextlib.redirect_stderr(io.StringIO()):
            config.load("config.json")
        game = Game.__new__(Game)
        game.config = config
        with patch("src.game.generate_maze", wraps=generate_maze) as generate:
            game.level_number = 1
            first = game.create_level()
            generate.assert_called_with(15, 15, 42)
            first_cells = first.grid.cells
            game.score, game.lives = 123, 2
            game.level_number = 2
            second = game.create_level()
            generate.assert_called_with(20, 15, None)
            self.assertEqual((second.grid.width, second.grid.height), (20, 15))
            self.assertEqual((game.score, game.lives), (123, 2))
            game.level_number = 1
            self.assertEqual(game.create_level().grid.cells, first_cells)

    def test_generator_failure(self) -> None:
        """Package failures become clear adapter errors."""
        with patch(
            "src.maze.MazeGenerator", side_effect=RuntimeError("failed")
        ):
            with self.assertRaises(MazeError):
                generate_maze(15, 15, 42)


if __name__ == "__main__":
    unittest.main()
