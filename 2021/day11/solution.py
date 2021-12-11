with open("input.txt") as f:
    grid = [[int(c) for c in line.strip()] for line in f]


def step(grid):
    flashed = set()
    stack = []
    for r in range(10):
        for c in range(10):
            grid[r][c] += 1
            if grid[r][c] > 9:
                stack.append((r, c))
    while stack:
        r, c = stack.pop()
        if (r, c) in flashed:
            continue
        flashed.add((r, c))
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                nr, nc = r + dr, c + dc
                if 0 <= nr < 10 and 0 <= nc < 10 and (nr, nc) not in flashed:
                    grid[nr][nc] += 1
                    if grid[nr][nc] > 9:
                        stack.append((nr, nc))
    for r, c in flashed:
        grid[r][c] = 0
    return len(flashed)


total = 0
n = 0
while True:
    n += 1
    flashes = step(grid)
    total += flashes
    if n == 100:
        print("Part 1:", total)
    if flashes == 100:
        print("Part 2:", n)
        break
