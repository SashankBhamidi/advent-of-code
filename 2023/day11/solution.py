from itertools import combinations

grid = open("input.txt").read().split()
galaxies = [(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "#"]
empty_rows = [r for r, row in enumerate(grid) if "#" not in row]
empty_cols = [c for c in range(len(grid[0])) if all(row[c] == "." for row in grid)]


def total(factor):
    s = 0
    for (r1, c1), (r2, c2) in combinations(galaxies, 2):
        rows = sum(1 for r in empty_rows if min(r1, r2) < r < max(r1, r2))
        cols = sum(1 for c in empty_cols if min(c1, c2) < c < max(c1, c2))
        s += abs(r1 - r2) + abs(c1 - c2) + (rows + cols) * (factor - 1)
    return s


print("Part 1:", total(2))
print("Part 2:", total(1000000))
