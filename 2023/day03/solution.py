import re
from collections import defaultdict

grid = open("input.txt").read().split()
p1 = 0
gears = defaultdict(list)

for r, row in enumerate(grid):
    for m in re.finditer(r"\d+", row):
        n = int(m.group())
        touching = False
        for rr in range(r - 1, r + 2):
            for cc in range(m.start() - 1, m.end() + 1):
                if 0 <= rr < len(grid) and 0 <= cc < len(row):
                    ch = grid[rr][cc]
                    if ch != "." and not ch.isdigit():
                        touching = True
                        if ch == "*":
                            gears[(rr, cc)].append(n)
        if touching:
            p1 += n

print("Part 1:", p1)
print("Part 2:", sum(v[0] * v[1] for v in gears.values() if len(v) == 2))
