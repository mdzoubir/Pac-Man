#!/usr/bin/env python3
"""Entry point for the Pac-Man game.

Usage:
    python3 pac-man.py config.json
"""

from __future__ import annotations

import sys


USAGE = "Usage: python3 pac-man.py <config.json>"


def main(argv: list[str]) -> int:
    """Parse arguments, load the configuration and start the game.

    Args:
        argv: Command line arguments, excluding the program name.

    Returns:
        Process exit code: 0 on success, 1 on any handled error.
    """
    if len(argv) != 1:
        print(USAGE, file=sys.stderr)
        return 1

    config_path = argv[0]
    if not config_path.endswith(".json"):
        print("Error: the configuration file must be a .json file.",
              file=sys.stderr)
        return 1

    try:
        from src.config_loader import load_config
        from src.game import Game

        config = load_config(config_path)
        game = Game(config)
        game.run()
    except KeyboardInterrupt:
        print("\nInterrupted by user.")
        return 0
    except Exception as exc:  # last-resort net: never show a traceback
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
