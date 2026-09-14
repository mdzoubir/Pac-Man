"""Load, validate and clamp the JSON configuration file.

The configuration format is JSON extended with '#' line comments.
Any missing or invalid value falls back to a documented default; any
unknown key is ignored. This module never raises for a malformed
configuration, it logs and continues.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


DEFAULTS: dict[str, Any] = {
    "highscore_filename": "highscores.json",
    "levels": 10,
    "width": 21,
    "height": 21,
    "lives": 3,
    "pacgum": 42,
    "points_per_pacgum": 10,
    "points_per_super_pacgum": 50,
    "points_per_ghost": 200,
    "seed": 42,
    "level_max_time": 90,
    "super_pacgum_duration": 8,
    "ghost_respawn_delay": 5,
    "player_speed": 6.0,
    "ghost_speed": 5.0,
}

# key -> (expected type, minimum, maximum). None means unbounded.
BOUNDS: dict[str, tuple[type, Any, Any]] = {
    "levels": (int, 10, 999),
    "width": (int, 11, 101),
    "height": (int, 11, 101),
    "lives": (int, 1, 99),
    "pacgum": (int, 1, 9999),
    "points_per_pacgum": (int, 0, 100000),
    "points_per_super_pacgum": (int, 0, 100000),
    "points_per_ghost": (int, 0, 100000),
    "seed": (int, 0, 2**31 - 1),
    "level_max_time": (int, 5, 3600),
    "super_pacgum_duration": (int, 1, 600),
    "ghost_respawn_delay": (int, 0, 600),
    "player_speed": (float, 0.5, 60.0),
    "ghost_speed": (float, 0.5, 60.0),
}


class ConfigError(Exception):
    """Raised when the configuration file cannot be read at all."""


@dataclass(frozen=True)
class Config:
    """Validated game configuration.

    Every field mirrors a key of the configuration file and is
    guaranteed to be present and within its documented range.
    """

    highscore_filename: str
    levels: int
    width: int
    height: int
    lives: int
    pacgum: int
    points_per_pacgum: int
    points_per_super_pacgum: int
    points_per_ghost: int
    seed: int
    level_max_time: int
    super_pacgum_duration: int
    ghost_respawn_delay: int
    player_speed: float
    ghost_speed: float


def strip_comments(text: str) -> str:
    """Remove '#' line comments from a JSON document.

    A '#' inside a JSON string literal must NOT be treated as a
    comment marker.

    Args:
        text: Raw file contents.

    Returns:
        The same document with comment lines removed.
    """
    raise NotImplementedError


def validate(raw: dict[str, Any]) -> Config:
    """Validate a raw mapping and build a Config.

    Missing keys fall back to DEFAULTS, values of the wrong type fall
    back to DEFAULTS, and out-of-range values are clamped to BOUNDS.
    Every correction is logged to stdout. Unknown keys are ignored.

    Args:
        raw: Mapping parsed from the configuration file.

    Returns:
        A fully populated Config.
    """
    raise NotImplementedError


def load_config(path: str) -> Config:
    """Read, parse and validate a configuration file.

    Args:
        path: Path to a .json configuration file.

    Returns:
        A validated Config.

    Raises:
        ConfigError: If the file is missing, unreadable, or not valid
            JSON once comments have been stripped.
    """
    raise NotImplementedError
