import heapq
from collections import deque
from math import prod

from scipy.optimize import linear_sum_assignment

regions = [r.split() for r in open("input.txt").read().strip().split("\n\n")]
MOVES = ((-1, 0), (1, 0), (0, -1), (0, 1))


def bfs(grid, start):
    dist = {start: 0}
    queue = deque([start])
    while queue:
        r, c = queue.popleft()
        for dr, dc in MOVES:
            n = (r + dr, c + dc)
            if grid[n[0]][n[1]] != "#" and n not in dist:
                dist[n] = dist[(r, c)] + 1
                queue.append(n)
    return dist


def spots(grid, ch):
    return [(r, c) for r, row in enumerate(grid) for c, x in enumerate(row) if x == ch]


def one_at_a_time(grid):
    robots, shelters = spots(grid, "@"), spots(grid, "S")
    dists = [bfs(grid, rb) for rb in robots]
    # robots move one at a time and can swap who goes where, so blocking never costs extra:
    # it's just the cheapest way to hand out shelters
    cost = [[d.get(s, 10**9) for s in shelters] for d in dists]
    rows, cols = linear_sum_assignment(cost)
    return sum(cost[r][c] for r, c in zip(rows, cols))


def broadcast(grid):
    # every robot sits in its own walled-off pocket, so they never bump into each other.
    # a* over all robots at once; no robot can beat its own shortest path to a shelter
    pockets = []
    for p in spots(grid, "@"):
        cells = list(bfs(grid, p))
        idx = {q: i for i, q in enumerate(cells)}
        step = [[idx.get((r + dr, c + dc), i) for dr, dc in MOVES] for i, (r, c) in enumerate(cells)]
        home = next(idx[q] for q in cells if grid[q[0]][q[1]] == "S")
        to_home = bfs(grid, cells[home])
        pockets.append((step, home, [to_home[q] for q in cells]))

    def h(state):
        return max(p[2][x] for p, x in zip(pockets, state))

    start = tuple(0 for _ in pockets)  # bfs puts the robot's own cell first
    best = {start: 0}
    heap = [(h(start), 0, start)]
    while heap:
        _, g, state = heapq.heappop(heap)
        if g > best[state]:
            continue
        if all(x == p[1] for p, x in zip(pockets, state)):
            return g
        for k in range(4):
            new = tuple(p[0][x][k] for p, x in zip(pockets, state))
            if g + 1 < best.get(new, float("inf")):
                best[new] = g + 1
                heapq.heappush(heap, (g + 1 + h(new), g + 1, new))


print("Part 1:", prod(one_at_a_time(g) for g in regions))
print("Part 2:", prod(broadcast(g) for g in regions))
