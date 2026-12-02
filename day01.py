"""Advent of Code 2026, Tag 1.

Starten:  python day01.py            (liest inputs/day01.txt)
          python day01.py inputs/beispiel01.txt
"""
import sys
from collections import Counter
from math import prod
from pathlib import Path


def parse(text: str) -> list[int]:
    return [int(value) for value in text.split()]


def solve(ids: list[int]) -> tuple[int, int]:
    ranked = Counter(ids).most_common()
    if len(ranked) < 3:
        raise ValueError("Die Eingabe muss mindestens drei verschiedene IDs enthalten.")
    return prod(i for i, _ in ranked[:3]), prod(i for i, _ in ranked[-3:])


if __name__ == "__main__":
    default = Path(__file__).parent / "inputs" / "day01.txt"
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else default
    ids = parse(path.read_text())
    first, second = solve(ids)
    print("Teil 1:", first)
    print("Teil 2:", second)
