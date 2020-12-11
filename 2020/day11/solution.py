with open("input.txt") as f:
    start = [list(line) for line in f.read().splitlines()]

rows = len(start)
cols = len(start[0])
directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]


def count_near(grid, r, c, look_far):
    count = 0
    for dr, dc in directions:
        rr, cc = r + dr, c + dc
        while 0 <= rr < rows and 0 <= cc < cols:
            if grid[rr][cc] == "#":
                count += 1
                break
            if grid[rr][cc] == "L" or not look_far:
                break
            rr += dr
            cc += dc
    return count


def simulate(look_far, limit):
    grid = [row[:] for row in start]
    while True:
        new = [row[:] for row in grid]
        changed = False
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == ".":
                    continue
                n = count_near(grid, r, c, look_far)
                if grid[r][c] == "L" and n == 0:
                    new[r][c] = "#"
                    changed = True
                elif grid[r][c] == "#" and n >= limit:
                    new[r][c] = "L"
                    changed = True
        grid = new
        if not changed:
            return sum(row.count("#") for row in grid)


print("Part 1:", simulate(False, 4))
print("Part 2:", simulate(True, 5))
