"""Advent of Code 2026 Day 1: Dusty Shed. https://adventofcode.com/2026/day/1"""
import sys
from collections import Counter
from math import prod
from pathlib import Path


def parse(text: str) -> Counter:
    return Counter(text.split())


def part1(text: str) -> int:
    return prod(int(i) for i, _ in parse(text).most_common(3))


def part2(text: str) -> int:
    least = sorted(parse(text).items(), key=lambda kv: kv[1])[:3]
    return prod(int(i) for i, _ in least)


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.txt")
    text = path.read_text()
    print("Part 1:", part1(text))
    print("Part 2:", part2(text))
