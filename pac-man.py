import sys
import json
from typing import Any


DEFAULTS: dict[str, Any] = {
    "width": 20,
    "height": 20,
    "lives": 3,
    "level_max_time": 90,
    "seed": 42,
    "points_per_pacgum": 10,
    "points_per_super_pacgum": 50,
    "points_per_ghost": 200,
    "highscore_filename": "highscore.json",
}

def config_check(path: str) -> dict[str, Any]:
    try:
        with open(path, 'r') as config_file:
            content = config_file.readlines()
        kept_lines = []
        for line in content:
            if not line.strip() or line.strip().startswith('#'):
                continue
            kept_lines.append(line)
        cleaned = "".join(kept_lines)
    except FileNotFoundError as e:
        print(f"Config file not found: {e}", file=sys.stderr)
        sys.exit(1)

    try:
        config = json.loads(cleaned)
    except json.JSONDecodeError as e:
        print("ERROR IN THE CONFIG FILE JSON FORMAT", e)
        return DEFAULTS
    return config


def main() -> None:
    if len(sys.argv) != 2:
        print(f"Usage: python3 {sys.argv[0]} <config.json> or "
              "make run", file=sys.stderr)
        sys.exit(1)

    config = config_check(sys.argv[1])
    print(config)


if __name__ == "__main__":
    main()
