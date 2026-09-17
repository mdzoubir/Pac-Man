import sys
from src.config_loader import parse_config


def main() -> None:
    if len(sys.argv) != 2:
        print(f"Usage: python3 {sys.argv[0]} <config.json>", file=sys.stderr)
        sys.exit(1)

    config = parse_config(sys.argv[1])
    print(config)


if __name__ == "__main__":
    main()
