import re

board, path = open("input.txt").read().split("\n\n")
rows = board.split("\n")
W = max(map(len, rows))
grid = [r.ljust(W) for r in rows]
steps = re.findall(r"\d+|[LR]", path)
MOVE = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # right down left up


def flat_wrap(r, c, d):
    dr, dc = MOVE[d]
    r, c = (r - dr) % len(grid), (c - dc) % W
    while grid[r][c] != " ":
        r, c = (r - dr) % len(grid), (c - dc) % W
    return (r + dr) % len(grid), (c + dc) % W, d


def cube_wrap(r, c, d):
    # hand folded for my layout:
    #  .AB
    #  .C.
    #  DE.
    #  F..
    br, bc = r // 50, c // 50
    if d == 3 and (br, bc) == (0, 1): return c + 100, 0, 0        # A up -> F
    if d == 2 and (br, bc) == (0, 1): return 149 - r, 0, 0        # A left -> D
    if d == 3 and (br, bc) == (0, 2): return 199, c - 100, 3      # B up -> F
    if d == 0 and (br, bc) == (0, 2): return 149 - r, 99, 2       # B right -> E
    if d == 1 and (br, bc) == (0, 2): return c - 50, 99, 2        # B down -> C
    if d == 0 and (br, bc) == (1, 1): return 49, r + 50, 3        # C right -> B
    if d == 2 and (br, bc) == (1, 1): return 100, r - 50, 1       # C left -> D
    if d == 3 and (br, bc) == (2, 0): return c + 50, 50, 0        # D up -> C
    if d == 2 and (br, bc) == (2, 0): return 149 - r, 50, 0       # D left -> A
    if d == 0 and (br, bc) == (2, 1): return 149 - r, 149, 2      # E right -> B
    if d == 1 and (br, bc) == (2, 1): return c + 100, 49, 2       # E down -> F
    if d == 0 and (br, bc) == (3, 0): return 149, r - 100, 3      # F right -> E
    if d == 1 and (br, bc) == (3, 0): return 0, c + 100, 1        # F down -> B
    if d == 2 and (br, bc) == (3, 0): return 0, r - 100, 1        # F left -> A
    raise ValueError((r, c, d))


def walk(wrap):
    r, c, d = 0, grid[0].index("."), 0
    for s in steps:
        if s == "L":
            d = (d - 1) % 4
        elif s == "R":
            d = (d + 1) % 4
        else:
            for _ in range(int(s)):
                nr, nc, nd = r + MOVE[d][0], c + MOVE[d][1], d
                if not (0 <= nr < len(grid) and 0 <= nc < W) or grid[nr][nc] == " ":
                    nr, nc, nd = wrap(r, c, d)
                if grid[nr][nc] == "#":
                    break
                r, c, d = nr, nc, nd
    return 1000 * (r + 1) + 4 * (c + 1) + d


print("Part 1:", walk(flat_wrap))
print("Part 2:", walk(cube_wrap))
