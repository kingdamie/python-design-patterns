# usage:
#   python main.py            (all patterns)
#   python main.py observer   (one pattern)
import importlib
import sys

from patterns import PATTERNS


def run(name: str) -> None:
    print("=" * 60)
    print(f" {name.upper()} PATTERN")
    print("=" * 60)
    importlib.import_module(f"patterns.{name}").demo()
    print()


def main() -> None:
    chosen = sys.argv[1:] or PATTERNS
    for name in chosen:
        if name not in PATTERNS:
            print(f"Unknown pattern '{name}'. Choose from: {', '.join(PATTERNS)}")
            sys.exit(1)
        run(name)


if __name__ == "__main__":
    main()
