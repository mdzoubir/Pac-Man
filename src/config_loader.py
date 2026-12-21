"""Load, validate and clamp the game configuration from a JSON file."""

import json
from typing import Any
import sys


CONFIG_SPEC: dict[str, dict[str, Any]] = {
    "lives": {"type": int, "min": 1,  "max": 10,  "default": 3},
    "level_max_time": {"type": int, "min": 10, "max": 600, "default": 90},
    "seed": {"type": int, "min": 1,  "max": 2**31, "default": 42},
    "pacgum": {"type": int, "min": 1,  "max": 10000, "default": 42},
    "points_per_pacgum": {"type": int, "min": 1, "max": 100, "default": 10},
    "points_per_super_pacgum":
        {"type": int, "min": 1, "max": 100, "default": 50},
    "points_per_ghost": {"type": int, "min": 1, "max": 200, "default": 200},
    "super_pacgum_duration": {"type": int, "min": 1, "max": 30, "default": 7},
    "ghost_respawn_delay": {"type": int, "min": 1, "max": 30, "default": 5},
    "highscore_filename":
        {"type": str, "min": None, "max": None, "default": "highscores.json"},
    "levels": {"type": list, "min": None, "max": None, "default": []},
}


class Config:
    """Validated game configuration loaded from a JSON file."""

    def note(self, msg: str) -> None:
        """Print a short config warning to stderr.

        Args:
            msg: The warning text to show.
        """
        print(f"[config] {msg}", file=sys.stderr)

    def reject_duplicate_keys(
        self, pairs: list[tuple[str, Any]],
    ) -> dict[str, Any]:
        """Reject ambiguous JSON objects, including nested level objects.

        Args:
            pairs: Key-value pairs produced by json.loads object_pairs_hook.

        Returns:
            Dictionary built from the unique key-value pairs.

        Raises:
            ValueError: If any key appears more than once in the object.
        """
        result: dict[str, Any] = {}
        for key, value in pairs:
            if key not in CONFIG_SPEC and key not in ("width", "height"):
                continue
            if key in result:
                raise ValueError(f"Duplicate config key: {key}")
            result[key] = value
        return result

    def fix_value(self, key: str, value: Any, spec: dict[str, Any]) -> Any:
        """Return a safe value for one config key, applying defaults.

        Args:
            key: The config key, used only in warnings.
            value: The raw value read from the file.
            spec: Its spec, with "type", "min", "max" and "default".

        Returns:
            The value if valid, clamped to range if out of range, or the
            default if the type is wrong or string is empty.
        """
        if type(value) is not spec["type"]:
            self.note(
                f"{key} has wrong type (got {value}), "
                f"using default {spec['default']}"
            )
            return spec["default"]

        if spec["type"] is str and not value.strip():
            self.note(
                f"{key} cannot be empty, "
                f"using default {spec['default']}"
            )
            return spec["default"]

        if spec["type"] is int and (
            value < spec["min"] or value > spec["max"]
        ):
            clamped = max(spec["min"], min(value, spec["max"]))
            self.note(
                f"{key} out of range (got {value}), clamped to {clamped}")
            return clamped

        return value

    def __init__(self) -> None:
        """Create an empty config."""
        self.values: dict[str, Any] = {}

    def load(self, path: str) -> None:
        """Load and validate a config file, storing the result.

        Args:
            path: Path to the JSON config file.
        """
        parsed = self.read_file(path)
        self.values = self.validate(parsed)

    def read_file(self, path: str) -> dict[str, Any]:
        """Read a config file, strip comment lines, and parse it as JSON.

        Args:
            path: Path to the JSON config file.

        Returns:
            The parsed object, or an empty dict if it is not an object.

        Raises:
            ValueError: If the file cannot be read or is invalid JSON.
        """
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
        except Exception as e:
            raise ValueError(f"Cannot read config file: {e}")

        try:
            config = json.loads(
                cleaned, object_pairs_hook=self.reject_duplicate_keys)
        except json.JSONDecodeError:
            raise ValueError(f"Invalid JSON in {path}")

        if not isinstance(config, dict):
            self.note("config must be a JSON object")
            return {}
        return config

    def validate(self, parsed: dict[str, Any]) -> dict[str, Any]:
        """Merge parsed values with defaults, validating each key.

        Args:
            parsed: The raw values read from the config file.

        Returns:
            Every known key with a valid value, and at least ten levels.
        """
        result = {}

        for key, spec in CONFIG_SPEC.items():
            if key not in parsed:
                self.note(f"{key} missing, using default {spec['default']}")
                result[key] = spec["default"]
            else:
                result[key] = self.fix_value(key, parsed[key], spec)

        levels = []
        level_specs = {
            "width": {"type": int, "min": 14, "max": 50, "default": 15},
            "height": {"type": int, "min": 10, "max": 50, "default": 15},
        }
        for index, entry in enumerate(result["levels"]):
            if not isinstance(entry, dict):
                self.note(f"levels[{index}] invalid, using default dimensions")
                levels.append({"width": 15, "height": 15})
                continue
            dimensions = {}
            for key in ("width", "height"):
                if key not in entry:
                    self.note(
                        f"levels[{index}].{key} missing, using default 15")
                    dimensions[key] = 15
                else:
                    dimensions[key] = self.fix_value(
                        f"levels[{index}].{key}", entry[key], level_specs[key],
                    )
            levels.append(dimensions)
        if len(levels) < 10:
            self.note("fewer than ten levels, adding default 15x15 levels")
            levels += ({"width": 15, "height": 15}
                       for _ in range(10 - len(levels)))
        result["levels"] = levels
        return result

    def get(self, key: str) -> Any:
        """Return the value for key, or None if not present.

        Args:
            key: The config key to look up.

        Returns:
            The stored value, or None if the key is absent.
        """
        return self.values.get(key)
