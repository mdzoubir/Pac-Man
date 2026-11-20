"""Configuration boundary and recovery tests, runnable with unittest."""

import contextlib
import io
from pathlib import Path
import tempfile
import unittest

from src.config_loader import Config


class ConfigTests(unittest.TestCase):
    """Verify configuration safety without graphics dependencies."""

    def setUp(self) -> None:
        """Capture expected warning messages."""
        self.warnings = contextlib.redirect_stderr(io.StringIO())
        self.warnings.__enter__()
        self.addCleanup(self.warnings.__exit__, None, None, None)

    def test_numeric_limits_and_boolean(self) -> None:
        """Clamp integers and reject booleans as numeric settings."""
        values = Config().validate({"lives": 100, "pacgum": -1,
                                    "points_per_ghost": True})
        self.assertEqual(values["lives"], 10)
        self.assertEqual(values["pacgum"], 1)
        self.assertEqual(values["points_per_ghost"], 200)

    def test_level_validation(self) -> None:
        """Repair invalid dimensions and pad the level sequence."""
        levels = Config().validate({"levels": [
            {"width": 200, "height": "bad"}, None,
        ]})["levels"]
        self.assertEqual(len(levels), 10)
        self.assertEqual(levels[0], {"width": 50, "height": 15})
        self.assertEqual(levels[1], {"width": 15, "height": 15})

    def test_defaults_are_independent(self) -> None:
        """Changing one configuration must not change another's defaults."""
        first = Config().validate({})
        first["levels"][0]["width"] = 40
        self.assertEqual(Config().validate({})["levels"][0]["width"], 15)

    def test_comments_errors_and_unknown_keys(self) -> None:
        """Preserve hashes inside strings and recover from file errors."""
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "config.json"
            path.write_text(
                '# comment\n{"highscore_filename": "high#score.json",'
                ' "unknown": 123}', encoding="utf-8",
            )
            config = Config()
            config.load(str(path))
            self.assertEqual(config.get("highscore_filename"),
                             "high#score.json")
            self.assertNotIn("unknown", config.values)
            for broken in ("{", ""):
                path.write_text(broken, encoding="utf-8")
                with self.assertRaises(ValueError):
                    config.load(str(path))
            path.write_text("[]", encoding="utf-8")
            config.load(str(path))
            self.assertEqual(config.get("lives"), 3)
            with self.assertRaises(ValueError):
                config.load(str(path.parent / "missing.json"))

    def test_exactly_ten_levels(self) -> None:
        """Pad short sequences and ignore entries after the tenth level."""
        for count in (0, 3, 10, 12):
            levels = [{"width": 15, "height": 15} for _ in range(count)]
            self.assertEqual(
                len(Config().validate({"levels": levels})["levels"]), 10,
            )


if __name__ == "__main__":
    unittest.main()
