import heapq

grid = open("input.txt").read().split()
start = next((r, row.index("S")) for r, row in enumerate(grid) if "S" in row)
end = next((r, row.index("E")) for r, row in enumerate(grid) if "E" in row)
DIRS = [(0, 1), (1, 0), (0, -1), (-1, 0)]


def dijkstra(sources):
    dist = {s: 0 for s in sources}
    heap = [(0, *s) for s in sources]
    while heap:
        d, r, c, k = heapq.heappop(heap)
        if d > dist[(r, c, k)]:
            continue
        dr, dc = DIRS[k]
        options = [(d + 1000, r, c, (k + 1) % 4), (d + 1000, r, c, (k - 1) % 4)]
        if grid[r + dr][c + dc] != "#":
            options.append((d + 1, r + dr, c + dc, k))
        for nd, nr, nc, nk in options:
            if nd < dist.get((nr, nc, nk), float("inf")):
                dist[(nr, nc, nk)] = nd
                heapq.heappush(heap, (nd, nr, nc, nk))
    return dist


fwd = dijkstra([(*start, 0)])
best = min(fwd.get((*end, k), float("inf")) for k in range(4))
print("Part 1:", best)

# run backwards from the end (facing flipped) and keep cells where both halves add up
back = dijkstra([(*end, k) for k in range(4)])
tiles = {(r, c) for (r, c, k), d in fwd.items() if d + back.get((r, c, (k + 2) % 4), float("inf")) == best}
print("Part 2:", len(tiles))
