"""A very small example Python script.

Run: python simple.py
"""

import sys


def main(name: str | None = None) -> int:
    """Print a greeting. Returns exit code 0 on success."""
    if not name:
        name = "world"
    print(f"Hello, {name}!")
    return 0


if __name__ == "__main__":
    # Allow optional name argument: python simple.py Alice
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    raise SystemExit(main(arg))
