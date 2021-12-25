with open("input.txt") as f:
    grid = [list(line) for line in f.read().split()]

rows, cols = len(grid), len(grid[0])
step = 0
while True:
    step += 1
    moved = False
    for herd, dr, dc in ((">", 0, 1), ("v", 1, 0)):
        moves = []
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == herd:
                    nr, nc = (r + dr) % rows, (c + dc) % cols
                    if grid[nr][nc] == ".":
                        moves.append((r, c, nr, nc))
        for r, c, nr, nc in moves:
            grid[r][c] = "."
            grid[nr][nc] = herd
        if moves:
            moved = True
    if not moved:
        break
print("Part 1:", step)
