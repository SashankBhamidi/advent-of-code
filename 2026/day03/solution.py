"""Advent of Code 2026 Day 3: Foggy Forest. https://adventofcode.com/2026/day/3"""
import sys
from pathlib import Path


def parse(text: str) -> list[str]:
    return text.strip().splitlines()


def part1(text: str) -> int:
    grid = parse(text)
    rows, cols = len(grid), len(grid[0])
    tree = lambda r, c: r < rows and grid[r][c] == "#"
    count = 0
    for r, line in enumerate(grid):
        trees = [c for c, ch in enumerate(line) if ch == "#"]
        for i, a in enumerate(trees):
            for b in trees[i + 1:]:
                d = b - a
                if tree(r + d, a) and tree(r + d, b):
                    count += 1
    return count


def part2(text: str) -> int:
    trees = {(r, c) for r, line in enumerate(parse(text)) for c, ch in enumerate(line) if ch == "#"}
    pts = list(trees)
    count = 0
    # Each directed edge p->q, turned 90 degrees, gives the other two corners.
    # Every square is found once per edge going round it, so 4 times.
    for r1, c1 in pts:
        for r2, c2 in pts:
            if (r1, c1) == (r2, c2):
                continue
            dr, dc = r2 - r1, c2 - c1
            if (r1 - dc, c1 + dr) in trees and (r2 - dc, c2 + dr) in trees:
                count += 1
    return count // 4


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.txt")
    text = path.read_text()
    print("Part 1:", part1(text))
    print("Part 2:", part2(text))
