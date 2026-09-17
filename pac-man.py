import sys
import json
from typing import Any


def config_check(path: str) -> dict[str, Any]:
    try:
        with open(sys.argv[1], 'r') as config:
            content = config.readlines()
        kept_lines = []
        for line in content:
            if not line.strip() or line.strip().startswith('#'):
                continue
            kept_lines.append(line)
        cleaned = "".join(kept_lines)
    except FileNotFoundError as e:
        print("FILE NOT FOUND", e)
    try:
        config = json.loads(cleaned)
    except json.JSONDecodeError as e:
        print("ERROR IN THE CONFIG FILE JSON FORMAT", e)
        sys.exit(1)
    print(cleaned)


def main():
    if len(sys.argv) != 2:
        print(f"Usage: python3 {sys.argv[0]} <config.json> or "
              "make run", file=sys.stderr)
        sys.exit(1)

    config = config_check(sys.argv[1])


if __name__ == "__main__":
    main()
