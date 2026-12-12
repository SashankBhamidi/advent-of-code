import heapq
import re
from collections import deque
from functools import cache

txt = open("input.txt").read()
parts = re.split(r'Room "(.)":\n\n', txt)[1:]
rooms = {}
for name, body in zip(parts[::2], parts[1::2]):
    template, mundane = body.strip().split("\n\n")
    rooms[name] = (template.split(), mundane.split())
N = len(rooms["T"][0])  # template and room size
H = N // 2               # doors sit in the middle of each wall
OPP = {"N": "S", "S": "N", "E": "W", "W": "E"}


def mundane_links(name):
    """door -> {other door: steps} inside one plain room"""
    grid = rooms[name][1]
    doors = {"N": (0, H), "E": (H, N - 1), "S": (N - 1, H), "W": (H, 0)}
    links = {}
    for a, start in doors.items():
        dist = {start: 0}
        queue = deque([start])
        while queue:
            r, c = queue.popleft()
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < N and 0 <= nc < N and grid[nr][nc] == "." and (nr, nc) not in dist:
                    dist[(nr, nc)] = dist[(r, c)] + 1
                    queue.append((nr, nc))
        links[a] = {b: dist[p] for b, p in doors.items() if b != a and p in dist}
    return links


@cache
def block(name, level):
    """shortest paths between the usable openings on the outside of a block.
    a port is (side, offset along that side). level 0 is one plain room."""
    if level == 0:
        links = mundane_links(name)
        return {(a, H): {(b, H): d for b, d in to.items()} for a, to in links.items() if to}

    size = N ** level  # cells along a side of each sub-block
    template = rooms[name][0]
    subs = [[block(template[i][j], level - 1) for j in range(N)] for i in range(N)]

    def neighbours(i, j, port):
        # moves inside sub-block (i, j), plus the single step through a doorway into the next one
        for other, d in subs[i][j][port].items():
            yield (i, j, other), d
        side, off = port
        di, dj = {"N": (-1, 0), "S": (1, 0), "W": (0, -1), "E": (0, 1)}[side]
        ni, nj = i + di, j + dj
        if 0 <= ni < N and 0 <= nj < N and (OPP[side], off) in subs[ni][nj]:
            yield (ni, nj, (OPP[side], off)), 1

    # openings on the outside of this block, in this block's own coordinates
    outside = {}
    for i in range(N):
        for j in range(N):
            for side, off in subs[i][j]:
                if (side == "N" and i == 0) or (side == "S" and i == N - 1):
                    outside[(i, j, (side, off))] = (side, j * size + off)
                if (side == "W" and j == 0) or (side == "E" and j == N - 1):
                    outside[(i, j, (side, off))] = (side, i * size + off)

    result = {}
    for start, port in outside.items():
        dist = {start: 0}
        heap = [(0, start)]
        reach = {}
        while heap:
            d, node = heapq.heappop(heap)
            if d > dist[node]:
                continue
            if node in outside and node != start:
                reach[outside[node]] = d
            for nxt, w in neighbours(*node):
                if d + w < dist.get(nxt, float("inf")):
                    dist[nxt] = d + w
                    heapq.heappush(heap, (d + w, nxt))
        if reach:
            result[port] = reach
    return result


# start from T's template, 8 expansions, then every room laid out plainly: 9 levels of nesting
whole = block("T", 9)
print("Part 1:", min(d for (side, _), to in whole.items() if side == "W"
                     for (side2, _), d in to.items() if side2 == "E"))
