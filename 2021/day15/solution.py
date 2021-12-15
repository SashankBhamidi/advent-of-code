import heapq

with open("input.txt") as f:
    grid = [[int(c) for c in line.strip()] for line in f]


def lowest_risk(grid):
    rows, cols = len(grid), len(grid[0])
    best = {(0, 0): 0}
    heap = [(0, 0, 0)]
    while heap:
        risk, r, c = heapq.heappop(heap)
        if (r, c) == (rows - 1, cols - 1):
            return risk
        if risk > best[(r, c)]:
            continue
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < rows and 0 <= nc < cols:
                new = risk + grid[nr][nc]
                if new < best.get((nr, nc), float("inf")):
                    best[(nr, nc)] = new
                    heapq.heappush(heap, (new, nr, nc))


print("Part 1:", lowest_risk(grid))

n = len(grid)
big = [[(grid[r % n][c % n] + r // n + c // n - 1) % 9 + 1 for c in range(5 * n)] for r in range(5 * n)]
print("Part 2:", lowest_risk(big))
