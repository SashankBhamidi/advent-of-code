from collections import defaultdict
from itertools import permutations

grid = open("input.txt").read().split()
R, C = len(grid), len(grid[0])
antennas = defaultdict(list)
for r, row in enumerate(grid):
    for c, ch in enumerate(row):
        if ch != ".":
            antennas[ch].append((r, c))

inside = lambda r, c: 0 <= r < R and 0 <= c < C
p1, p2 = set(), set()
for spots in antennas.values():
    for (r1, c1), (r2, c2) in permutations(spots, 2):
        dr, dc = r2 - r1, c2 - c1
        if inside(r2 + dr, c2 + dc):
            p1.add((r2 + dr, c2 + dc))
        r, c = r2, c2
        while inside(r, c):
            p2.add((r, c))
            r, c = r + dr, c + dc

print("Part 1:", len(p1))
print("Part 2:", len(p2))
