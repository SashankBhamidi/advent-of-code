grid = [list(map(int, row)) for row in open("input.txt").read().split()]
R, C = len(grid), len(grid[0])


def trails(r, c):
    """list of 9s reached, one entry per distinct path"""
    if grid[r][c] == 9:
        return [(r, c)]
    ends = []
    for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
        if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] == grid[r][c] + 1:
            ends += trails(nr, nc)
    return ends


heads = [trails(r, c) for r in range(R) for c in range(C) if grid[r][c] == 0]
print("Part 1:", sum(len(set(t)) for t in heads))
print("Part 2:", sum(len(t) for t in heads))
