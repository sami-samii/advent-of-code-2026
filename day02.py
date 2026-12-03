"""Advent of Code 2026, Tag 2: Fulminating Farmland."""

import sys
from collections import Counter
from pathlib import Path


COLORS = "roygbv"


def distance(program: str) -> int:
    position = 0
    for color in "".join(program.split()):
        target = COLORS.index(color)
        steps = (target - position) % len(COLORS)
        position += steps or len(COLORS)
    return position


def rearranged_distance(program: str) -> int:
    counts = Counter("".join(program.split()))
    # Exhaust red first, then each remaining color in reverse cyclic order.
    order = COLORS[0] + COLORS[:0:-1]
    return distance("".join(color * counts[color] for color in order))


if __name__ == "__main__":
    default = Path(__file__).parent / "inputs" / "day02.txt"
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else default
    program = path.read_text()
    print("Teil 1:", distance(program))
    print("Teil 2:", rearranged_distance(program))
