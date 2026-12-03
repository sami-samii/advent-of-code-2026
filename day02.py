"""Advent of Code 2026, Tag 2: Fulminating Farmland."""

import sys
from pathlib import Path


def distance(program: str) -> int:
    colors = "roygbv"
    position = 0
    for color in "".join(program.split()):
        target = colors.index(color)
        steps = (target - position) % len(colors)
        position += steps or len(colors)
    return position


if __name__ == "__main__":
    default = Path(__file__).parent / "inputs" / "day02.txt"
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else default
    print("Teil 1:", distance(path.read_text()))
