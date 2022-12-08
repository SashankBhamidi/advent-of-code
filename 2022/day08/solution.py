grid = [list(map(int, line)) for line in open("input.txt").read().split()]
n = len(grid)


def lines_of_sight(r, c):
    row = grid[r]
    col = [grid[i][c] for i in range(n)]
    return [row[:c][::-1], row[c + 1:], col[:r][::-1], col[r + 1:]]


visible = 0
best = 0
for r in range(n):
    for c in range(n):
        h = grid[r][c]
        views = lines_of_sight(r, c)
        if any(all(t < h for t in v) for v in views):
            visible += 1
        score = 1
        for v in views:
            seen = 0
            for t in v:
                seen += 1
                if t >= h:
                    break
            score *= seen
        best = max(best, score)

print("Part 1:", visible)
print("Part 2:", best)
