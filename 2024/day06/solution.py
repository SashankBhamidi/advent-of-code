grid = open("input.txt").read().split()
R, C = len(grid), len(grid[0])
walls = {(r, c) for r in range(R) for c in range(C) if grid[r][c] == "#"}
start = next((r, row.index("^")) for r, row in enumerate(grid) if "^" in row)


def patrol(walls):
    """returns the visited cells, or None if the guard loops"""
    (r, c), (dr, dc) = start, (-1, 0)
    seen = set()
    while 0 <= r < R and 0 <= c < C:
        if (r, c, dr, dc) in seen:
            return None
        seen.add((r, c, dr, dc))
        if (r + dr, c + dc) in walls:
            dr, dc = dc, -dr
        else:
            r, c = r + dr, c + dc
    return {(r, c) for r, c, _, _ in seen}


path = patrol(walls)
print("Part 1:", len(path))
print("Part 2:", sum(patrol(walls | {p}) is None for p in path if p != start))
