import sys
from src.config_loader import Config


def main() -> None:
    if len(sys.argv) != 2:
        print(f"Usage: python3 {sys.argv[0]} <config.json>", file=sys.stderr)
        sys.exit(1)

    config = Config()
    config.load(sys.argv[1])
    print(config.values)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
