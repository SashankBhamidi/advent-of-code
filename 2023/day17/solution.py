import heapq

grid = [list(map(int, row)) for row in open("input.txt").read().split()]
R, C = len(grid), len(grid[0])


def least_heat(lo, hi):
    # state: position + whether we last moved horizontally; each move is a full straight run
    heap = [(0, 0, 0, 0), (0, 0, 0, 1)]
    best = {}
    while heap:
        heat, r, c, horiz = heapq.heappop(heap)
        if (r, c) == (R - 1, C - 1):
            return heat
        if best.get((r, c, horiz), 1e9) < heat:
            continue
        dirs = [(1, 0), (-1, 0)] if horiz else [(0, 1), (0, -1)]
        for dr, dc in dirs:
            cost = heat
            for n in range(1, hi + 1):
                nr, nc = r + dr * n, c + dc * n
                if not (0 <= nr < R and 0 <= nc < C):
                    break
                cost += grid[nr][nc]
                if n >= lo:
                    key = (nr, nc, not horiz)
                    if cost < best.get(key, 1e9):
                        best[key] = cost
                        heapq.heappush(heap, (cost, nr, nc, not horiz))


print("Part 1:", least_heat(1, 3))
print("Part 2:", least_heat(4, 10))
