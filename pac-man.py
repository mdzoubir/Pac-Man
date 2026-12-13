"""Entry point: load the config and run the game."""

import sys
from pathlib import Path

from src.config_loader import Config
from src.ui.renderer import Renderer
from src.game import Game


def main() -> None:
    """Read the config path from the command line, then run the game."""
    if len(sys.argv) != 2:
        print(f"Usage: python3 {sys.argv[0]} <config.json>", file=sys.stderr)
        sys.exit(1)

    config_path = sys.argv[1].strip()

    if not config_path.lower().endswith(".json"):
        print(
            f"Error: Configuration file must be a .json file, "
            f"got '{config_path}'",
            file=sys.stderr,
        )
        sys.exit(1)

    config = Config()
    config.load(config_path)

    if Path(config_path).resolve() == Path(
        config.get("highscore_filename")
    ).resolve():
        raise ValueError("Config and highscore files must be different")

    renderer = Renderer()

    try:
        game = Game(config, renderer)
        game.run()
    finally:
        renderer.close()


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
