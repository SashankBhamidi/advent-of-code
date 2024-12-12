grid = open("input.txt").read().split()
R, C = len(grid), len(grid[0])
seen = set()
p1 = p2 = 0

for r in range(R):
    for c in range(C):
        if (r, c) in seen:
            continue
        plant = grid[r][c]
        region = {(r, c)}
        stack = [(r, c)]
        while stack:
            cr, cc = stack.pop()
            for nr, nc in ((cr + 1, cc), (cr - 1, cc), (cr, cc + 1), (cr, cc - 1)):
                if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] == plant and (nr, nc) not in region:
                    region.add((nr, nc))
                    stack.append((nr, nc))
        seen |= region

        # fence pieces = (cell, direction it faces outward)
        fence = {(cr, cc, dr, dc) for cr, cc in region for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1))
                 if (cr + dr, cc + dc) not in region}
        # a side starts at a piece whose neighbour along the side isn't fenced the same way
        sides = sum((cr + dc, cc - dr, dr, dc) not in fence for cr, cc, dr, dc in fence)
        p1 += len(region) * len(fence)
        p2 += len(region) * sides

print("Part 1:", p1)
print("Part 2:", p2)
