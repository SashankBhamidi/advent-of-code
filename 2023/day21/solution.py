from collections import deque

grid = open("input.txt").read().split()
n = len(grid)
start = next((r, row.index("S")) for r, row in enumerate(grid) if "S" in row)


def reachable(steps):
    # bfs on the infinite tiled garden, count cells with matching parity
    dist = {start: 0}
    queue = deque([start])
    while queue:
        r, c = queue.popleft()
        if dist[(r, c)] == steps:
            continue
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if grid[nr % n][nc % n] != "#" and (nr, nc) not in dist:
                dist[(nr, nc)] = dist[(r, c)] + 1
                queue.append((nr, nc))
    return sum(1 for d in dist.values() if d % 2 == steps % 2)


print("Part 1:", reachable(64))

# the answer grows quadratically every n steps, fit it from three samples
target = 26501365
offset = target % n
y0, y1, y2 = (reachable(offset + k * n) for k in range(3))
x = target // n
a = (y2 - 2 * y1 + y0) // 2
b = y1 - y0 - a
print("Part 2:", a * x * x + b * x + y0)
