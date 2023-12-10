grid = open("input.txt").read().split()
PIPES = {"|": "NS", "-": "EW", "L": "NE", "J": "NW", "7": "SW", "F": "SE"}
STEP = {"N": (-1, 0), "S": (1, 0), "E": (0, 1), "W": (0, -1)}
OPP = {"N": "S", "S": "N", "E": "W", "W": "E"}

start = next((r, row.index("S")) for r, row in enumerate(grid) if "S" in row)

# figure out which pipe S really is
s_dirs = ""
for d, (dr, dc) in STEP.items():
    r, c = start[0] + dr, start[1] + dc
    if 0 <= r < len(grid) and 0 <= c < len(grid[0]) and OPP[d] in PIPES.get(grid[r][c], ""):
        s_dirs += d
s_pipe = next(p for p, ds in PIPES.items() if set(ds) == set(s_dirs))

loop = [start]
d = s_dirs[0]
pos = start
while True:
    pos = (pos[0] + STEP[d][0], pos[1] + STEP[d][1])
    if pos == start:
        break
    loop.append(pos)
    d = PIPES[grid[pos[0]][pos[1]]].replace(OPP[d], "")

print("Part 1:", len(loop) // 2)

# shoelace for the area, then pick's theorem for the points inside
area = abs(sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(loop, loop[1:] + loop[:1]))) // 2
print("Part 2:", area - len(loop) // 2 + 1)
