import json
from typing import Any
import sys


CONFIG_SPEC: dict[str, dict[str, Any]] = {
    "width": {"type": int, "min": 10, "max": 100, "default": 20},
    "height": {"type": int, "min": 10, "max": 100, "default": 20},
    "lives": {"type": int, "min": 1,  "max": 10,  "default": 3},
    "level_max_time": {"type": int, "min": 10, "max": 600, "default": 90},
    "seed": {"type": int, "min": 0,  "max": 2**31, "default": 42},
    "pacgum": {"type": int, "min": 1,  "max": 10000, "default": 42},
    "points_per_pacgum": {"type": int, "min": 1, "max": 100000, "default": 10},
    "points_per_super_pacgum":
        {"type": int, "min": 1, "max": 100000, "default": 50},
    "points_per_ghost": {"type": int, "min": 1, "max": 100000, "default": 200},
    "super_pacgum_duration": {"type": int, "min": 1, "max": 30, "default": 7},
    "ghost_respawn_delay": {"type": int, "min": 1, "max": 30, "default": 5},
    "highscore_filename":
        {"type": str,  "min": None, "max": None, "default": "highscore.json"},
    "level": {"type": list, "min": None, "max": None, "default": []},
}


def note(msg: str) -> None:
    """Print a short config warning to stderr."""
    print(f"[config] {msg}", file=sys.stderr)


def fix_value(key: str, value: Any, spec: dict[str, Any]) -> Any:
    """Return a safe value for one config key, applying defaults."""
    if type(value) is not spec["type"]:
        note(
            f"{key} has wrong type (got {value}), "
            f"using default {spec['default']}"
        )
        return spec["default"]

    if spec["type"] is int and (
        value < spec["min"] or value > spec["max"]
    ):
        note(f"{key} out of range (got {value}), "
             f"using default {spec['default']}")
        return spec["default"]

    return value


class Config:
    """Validated game configuration loaded from a JSON file."""

    def __init__(self) -> None:
        """Create an empty config."""
        self.values: dict[str, Any] = {}

    def load(self, path: str) -> None:
        """Load and validate a config file, storing the result."""
        parsed = self.read_file(path)
        self.values = self.validate(parsed)

    def read_file(self, path: str) -> dict[str, Any]:
        """Read a config file, strip comment lines, and parse it as JSON."""
        try:
            with open(path, "r", encoding="utf-8") as config_file:
                content = config_file.readlines()
            kept_lines = []
            for line in content:
                if (
                    not line.strip()
                    or line.strip().startswith("#")
                    or line.strip().startswith("//")
                ):
                    continue
                kept_lines.append(line)
            cleaned = "".join(kept_lines)
        except (OSError, UnicodeDecodeError) as e:
            note(f"cannot read config file: {e}")
            return {}

        try:
            config = json.loads(cleaned)
        except json.JSONDecodeError as e:
            raise ValueError("invalid JSON", e)

        if not isinstance(config, dict):
            note(f"config must be a JSON object, got {type(config).__name__}")
            return {}
        return config

    def validate(self, parsed: dict[str, Any]) -> dict[str, Any]:
        """Merge parsed values with defaults, validating each key."""
        result = {}

        for key, spec in CONFIG_SPEC.items():
            if key not in parsed:
                note(f"{key} missing, using default {spec['default']}")
                result[key] = spec["default"]
            else:
                result[key] = fix_value(key, parsed[key], spec)

        return result

    def get(self, key: str) -> Any:
        """Return the value for key, or None if not present."""
        return self.values.get(key)
