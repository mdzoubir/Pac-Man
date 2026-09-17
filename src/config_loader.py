import json
from typing import Any
import sys


CONFIG_SPEC: dict[str, dict[str, Any]] = {
    "width":            {"type": int, "min": 10, "max": 100, "default": 20},
    "height":           {"type": int, "min": 10, "max": 100, "default": 20},
    "lives":            {"type": int, "min": 1,  "max": 10,  "default": 3},
    "level_max_time":   {"type": int, "min": 10, "max": 600, "default": 90},
    "seed":             {"type": int, "min": 0,  "max": 2**31, "default": 42},
    "pacgum":           {"type": int, "min": 1,  "max": 10000, "default": 42},
    "points_per_pacgum":       {"type": int, "min": 1, "max": 100000, "default": 10},
    "points_per_super_pacgum": {"type": int, "min": 1, "max": 100000, "default": 50},
    "points_per_ghost":        {"type": int, "min": 1, "max": 100000, "default": 200},
    "highscore_filename": {"type": str,  "min": None, "max": None, "default": "highscore.json"},
    "level":              {"type": list, "min": None, "max": None, "default": []},
}


def note(msg: str) -> None:
    """Print a short config warning to stderr."""
    print(f"[config] {msg}", file=sys.stderr)


def fix_value(key: str, value: Any, spec: dict[str, Any]) -> Any:
    if type(value) is not spec["type"]:
        note(f"{key} has wrong type (got {value}), using default {spec['default']}")
        return spec["default"]

    if spec["type"] is int:
        if value < spec["min"] or value > spec["max"]:
            clamped = max(spec["min"], min(spec["max"], value))
            note(f"{key} out of range (got {value}), clamped to {clamped}")
            return clamped
    return value


def config_check(path: str) -> dict[str, Any]:
    try:
        with open(path, 'r') as config_file:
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
    except FileNotFoundError as e:
        note(f"config file not found: {e}")
        sys.exit(1)

    try:
        config = json.loads(cleaned)
    except json.JSONDecodeError as e:
        note(f"invalid JSON: {e}")
        return {}
    return config


def parse_config(path: str) -> dict[str, Any]:
    parsed = config_check(path)
    result = {}

    for key, spec in CONFIG_SPEC.items():
        if key not in parsed:
            note(f"{key} missing, using default {spec['default']}")
            result[key] = spec["default"]
        else:
            result[key] = fix_value(key, parsed[key], spec)

    return result
