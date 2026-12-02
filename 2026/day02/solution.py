"""Advent of Code 2026 Day 2: Fulminating Farmland. https://adventofcode.com/2026/day/2"""
import sys
from collections import Counter
from pathlib import Path

COLORS = "roygbv"


def parse(text: str) -> list[int]:
    return [COLORS.index(c) for c in text.strip()]


def step(cur: int, nxt: int) -> int:
    """Distance to the next waypoint of colour nxt; same colour is a full lap (6)."""
    return (nxt - cur - 1) % 6 + 1


def part1(text: str) -> int:
    cur = total = 0
    for nxt in parse(text):
        total += step(cur, nxt)
        cur = nxt
    return total


def part2(text: str) -> int:
    counts = Counter(parse(text))
    cur = total = 0
    for _ in range(sum(counts.values())):
        nxt = max((c for c in counts if counts[c]), key=lambda c: step(cur, c))
        total += step(cur, nxt)
        counts[nxt] -= 1
        cur = nxt
    return total


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.txt")
    text = path.read_text()
    print("Part 1:", part1(text))
    print("Part 2:", part2(text))
