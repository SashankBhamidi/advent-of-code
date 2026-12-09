import sys

sys.setrecursionlimit(100000)
grid = open("input.txt").read().split()
R, C = len(grid), len(grid[0])
CONNECTS = {"|": "NS", "-": "EW", "F": "SE", "7": "SW", "L": "NE", "J": "NW"}
COST = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
STEP = {"N": (-1, 0), "S": (1, 0), "E": (0, 1), "W": (0, -1)}
BACK = {"N": "S", "S": "N", "E": "W", "W": "E"}
cells = [(r, c) for r in range(R) for c in range(C) if grid[r][c] != "#"]


def nb(r, c, d):
    nr, nc = r + STEP[d][0], c + STEP[d][1]
    if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] != "#":
        return nr, nc
    return None


def propagate(opts):
    """arc consistency: a cell can only connect towards a neighbour that can connect back"""
    queue = list(opts)
    while queue:
        r, c = queue.pop()
        keep = set()
        for s in opts[(r, c)]:
            ok = True
            for d in "NSEW":
                n = nb(r, c, d)
                wants = d in CONNECTS[s]
                if n is None:
                    ok = not wants
                else:
                    back = {BACK[d] in CONNECTS[t] for t in opts[n]}
                    ok = wants in back
                if not ok:
                    break
            if ok:
                keep.add(s)
        if not keep:
            return False
        if keep != opts[(r, c)]:
            opts[(r, c)] = keep
            for d in "NSEW":
                n = nb(r, c, d)
                if n:
                    queue.append(n)
    return True


def score(opts):
    return sum(COST[next(iter(s))] * (1 + r + 1000 * c) for (r, c), s in opts.items() if len(s) == 1)


start = {p: {grid[p[0]][p[1]]} if grid[p[0]][p[1]] in CONNECTS else set(CONNECTS) for p in cells}
propagate(start)
print("Part 1:", score(start))


def one_loop(opts):
    # every cell is decided: walk from the first cell and check we see them all
    first = cells[0]
    prev, cur, steps = None, first, 0
    while True:
        s = next(iter(opts[cur]))
        nxt = [nb(*cur, d) for d in CONNECTS[s]]
        nxt = nxt[0] if nxt[0] != prev else nxt[1]
        prev, cur = cur, nxt
        steps += 1
        if cur == first:
            return steps == len(cells)


def closes_early(opts):
    # a fully decided path that comes back on itself before covering everything is a dead end
    seen = set()
    for p in cells:
        if p in seen or len(opts[p]) != 1:
            continue
        prev, cur, length = None, p, 0
        while True:
            seen.add(cur)
            s = opts[cur]
            if len(s) != 1:
                break
            nxt = [nb(*cur, d) for d in CONNECTS[next(iter(s))]]
            nxt = nxt[0] if nxt[0] != prev else nxt[1]
            prev, cur = cur, nxt
            length += 1
            if cur == p:
                if length != len(cells):
                    return True
                break
    return False


def solve(opts):
    if not propagate(opts) or closes_early(opts):
        return None
    open_cells = [p for p in cells if len(opts[p]) > 1]
    if not open_cells:
        return opts if one_loop(opts) else None
    p = min(open_cells, key=lambda q: len(opts[q]))
    for s in sorted(opts[p]):
        trial = {q: set(v) for q, v in opts.items()}
        trial[p] = {s}
        result = solve(trial)
        if result:
            return result
    return None


print("Part 2:", score(solve(start)))
