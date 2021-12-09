with open("input.txt") as f:
    grid = [[int(c) for c in line.strip()] for line in f]

rows, cols = len(grid), len(grid[0])


def neighbours(r, c):
    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        if 0 <= r + dr < rows and 0 <= c + dc < cols:
            yield r + dr, c + dc


lows = [(r, c) for r in range(rows) for c in range(cols)
        if all(grid[r][c] < grid[nr][nc] for nr, nc in neighbours(r, c))]
print("Part 1:", sum(grid[r][c] + 1 for r, c in lows))

sizes = []
for start in lows:
    seen = {start}
    stack = [start]
    while stack:
        r, c = stack.pop()
        for nr, nc in neighbours(r, c):
            if (nr, nc) not in seen and grid[nr][nc] != 9:
                seen.add((nr, nc))
                stack.append((nr, nc))
    sizes.append(len(seen))

sizes.sort()
print("Part 2:", sizes[-1] * sizes[-2] * sizes[-3])
