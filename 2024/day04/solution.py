grid = open("input.txt").read().split()
R, C = len(grid), len(grid[0])


def at(r, c):
    return grid[r][c] if 0 <= r < R and 0 <= c < C else ""


dirs = [(dr, dc) for dr in (-1, 0, 1) for dc in (-1, 0, 1) if dr or dc]
p1 = sum(
    all(at(r + dr * i, c + dc * i) == ch for i, ch in enumerate("XMAS"))
    for r in range(R) for c in range(C) for dr, dc in dirs
)

p2 = 0
for r in range(1, R - 1):
    for c in range(1, C - 1):
        if grid[r][c] == "A":
            d1 = at(r - 1, c - 1) + at(r + 1, c + 1)
            d2 = at(r - 1, c + 1) + at(r + 1, c - 1)
            if d1 in ("MS", "SM") and d2 in ("MS", "SM"):
                p2 += 1

print("Part 1:", p1)
print("Part 2:", p2)
