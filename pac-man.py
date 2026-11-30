"""Entry point: load the config and run the game."""

from pathlib import Path
import sys
from src.config_loader import Config
from src.ui.renderer import Renderer
from src.game import Game


def main() -> None:
    """Read the config path from the command line, then run the game."""
    if len(sys.argv) != 2:
        print(f"Usage: python3 {sys.argv[0]} <config.json>", file=sys.stderr)
        sys.exit(1)

    if Path(sys.argv[1]).suffix.lower() != ".json":
        print(
            f"Error: Configuration file must be a .json file, "
            f"got '{sys.argv[1]}'",
            file=sys.stderr,
        )
        sys.exit(1)

    config = Config()
    config.load(sys.argv[1])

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
