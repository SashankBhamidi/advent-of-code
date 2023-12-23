import sys

sys.setrecursionlimit(10000)
grid = open("input.txt").read().split()
R, C = len(grid), len(grid[0])
start, end = (0, grid[0].index(".")), (R - 1, grid[-1].index("."))
SLOPE = {">": (0, 1), "<": (0, -1), "v": (1, 0), "^": (-1, 0)}


def neighbours(r, c, slopes):
    ch = grid[r][c]
    moves = [SLOPE[ch]] if slopes and ch in SLOPE else SLOPE.values()
    for dr, dc in moves:
        nr, nc = r + dr, c + dc
        if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] != "#":
            yield nr, nc


def longest(slopes):
    # squash the maze down to junctions and the corridor lengths between them
    junctions = {start, end} | {(r, c) for r in range(R) for c in range(C)
                                if grid[r][c] != "#" and len(list(neighbours(r, c, False))) > 2}
    edges = {j: {} for j in junctions}
    for j in junctions:
        stack = [(j, 0)]
        seen = {j}
        while stack:
            pos, d = stack.pop()
            if d and pos in junctions:
                edges[j][pos] = max(edges[j].get(pos, 0), d)
                continue
            for nxt in neighbours(*pos, slopes):
                if nxt not in seen:
                    seen.add(nxt)
                    stack.append((nxt, d + 1))

    best = 0

    def dfs(pos, dist, visited):
        nonlocal best
        if pos == end:
            best = max(best, dist)
            return
        for nxt, d in edges[pos].items():
            if nxt not in visited:
                visited.add(nxt)
                dfs(nxt, dist + d, visited)
                visited.remove(nxt)

    dfs(start, 0, {start})
    return best


print("Part 1:", longest(True))
print("Part 2:", longest(False))
