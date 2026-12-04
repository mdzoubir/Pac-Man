"""Regression checks for config bounds, assets and game integration."""

import contextlib
import io
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from src.config_loader import Config, CONFIG_SPEC
from src.constants import SPRITES_DIR
from src.game import Game
from src.highscore import HighscoreTable
from src.maze import generate_maze
from src.ui.hud import Hud
from src.ui.renderer import Renderer


class DeliveryTests(unittest.TestCase):
    """Exercise supported boundaries and the cleaned asset set."""

    def config(self, levels: list[object]) -> Config:
        """Create validated config without changing the user's file."""
        config = Config()
        values = {key: spec['default'] for key, spec in CONFIG_SPEC.items()}
        values['levels'] = levels
        with contextlib.redirect_stderr(io.StringIO()):
            config.values = config.validate(values)
        return config

    def test_dimension_bounds(self) -> None:
        """Clamp widths to 14..50 and heights to 10..50 independently."""
        for width, height, expected in (
            (13, 9, (14, 10)), (14, 10, (14, 10)),
            (50, 50, (50, 50)), (51, 51, (50, 50)),
        ):
            with self.subTest(width=width, height=height):
                level = self.config([{'width': width, 'height': height}])
                self.assertEqual(level.get('levels')[0],
                                 dict(zip(('width', 'height'), expected)))

    def test_invalid_dimensions_and_entries(self) -> None:
        """Wrong types, booleans and malformed entries use safe defaults."""
        config = self.config([{'width': True, 'height': '10'}, None, {}])
        self.assertEqual(config.get('levels')[:3],
                         [{'width': 15, 'height': 15}] * 3)

    def test_level_count(self) -> None:
        """Pad fewer than ten levels and retain valid extra levels."""
        self.assertEqual(len(self.config([]).get('levels')), 10)
        self.assertEqual(len(self.config([{}] * 12).get('levels')), 12)

    def test_generator_rejects_invalid_sizes(self) -> None:
        """Direct callers cannot bypass the dimensions validation."""
        for width, height in ((13, 10), (14, 9), (True, 10), (14, 51)):
            with self.subTest(width=width, height=height):
                with self.assertRaises(ValueError):
                    generate_maze(width, height, 42)

    def test_minimum_maze_contains_42(self) -> None:
        """The smallest supported maze contains every closed pattern cell."""
        grid = generate_maze(14, 10, 42)
        pattern = ('1000111', '1000001', '1110111', '0010100', '0010111')
        for y, row in enumerate(pattern):
            for x, value in enumerate(row):
                if value == '1':
                    self.assertTrue(grid.is_closed(x + 3, y + 2))
        self.assertEqual(grid.cells, generate_maze(14, 10, 42).cells)

    def test_config_file_errors(self) -> None:
        """Missing, malformed and duplicate-key files raise clean errors."""
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'config.json'
            with self.assertRaises(ValueError):
                Config().load(str(path))
            for content in ('{"lives": 3,}', '{"lives": 3, "lives": 4}'):
                path.write_text(content)
                with self.assertRaises(ValueError):
                    Config().load(str(path))

    def test_highscore_roundtrip(self) -> None:
        """Retain only ten valid scores and recover from a corrupt file."""
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'scores.json'
            table = HighscoreTable(str(path))
            for index in range(12):
                table.add(f'P{index}', index * 100)
            with self.assertRaises(ValueError):
                table.add('   ', 100)
            table.save()
            restored = HighscoreTable(str(path))
            restored.load()
            self.assertEqual(restored.entries(), table.entries())
            self.assertEqual(len(restored.entries()), 10)
            path.write_text(json.dumps([['VALID', 2], ['BAD', True], []]))
            restored.load()
            self.assertEqual(restored.entries(), [('VALID', 2)])
            path.write_text('{')
            with contextlib.redirect_stdout(io.StringIO()):
                restored.load()
            self.assertEqual(restored.entries(), [])

    def test_cleaned_assets_and_screens(self) -> None:
        """Load all kept assets and exercise each screen and ghost state."""
        os.environ['SDL_VIDEODRIVER'] = 'dummy'
        os.environ['SDL_AUDIODRIVER'] = 'dummy'
        with tempfile.TemporaryDirectory() as directory:
            config = self.config([{'width': 14, 'height': 10}])
            config.values['highscore_filename'] = str(
                Path(directory) / 's.json')
            for size in ((1200, 800), (1800, 1200)):
                renderer = Renderer(*size)
                try:
                    for path in SPRITES_DIR.rglob('*.png'):
                        renderer.load_image(
                            path.relative_to(SPRITES_DIR).as_posix(), 16, 16)
                    game = Game(config, renderer)
                    game.start_new_game()
                    game.time_left = 90.0
                    for state in ('MENU', 'INSTRUCTIONS', 'HIGHSCORES',
                                  'PLAYING', 'PAUSED', 'GAME_OVER',
                                  'VICTORY', 'LEVEL_DONE'):
                        game.state = state
                        game._draw(Hud(renderer))
                    for ghost_state in ('chase', 'frightened', 'eaten'):
                        for direction in (1, 2, 4, 8):
                            game.level.player.direction = direction
                            for ghost in game.level.ghosts:
                                ghost.direction = direction
                                ghost.state = ghost_state
                            game.level.draw(renderer)
                    game.menu.selected_option = 0
                    game.menu.handle_key('up')
                    self.assertEqual(game.menu.handle_key('enter'), 'EXIT')
                    game.state = 'PAUSED'
                    game.pause_selected_option = 0
                    game._paused_keys('enter')
                    self.assertEqual(game.state, 'PLAYING')
                    game.state = 'PAUSED'
                    with patch.object(game.level, 'update') as update:
                        game._update(1.0)
                        update.assert_not_called()
                finally:
                    renderer.close()
