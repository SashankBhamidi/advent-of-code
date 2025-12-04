rolls = {(r, c) for r, row in enumerate(open("input.txt").read().split()) for c, ch in enumerate(row) if ch == "@"}
AROUND = [(dr, dc) for dr in (-1, 0, 1) for dc in (-1, 0, 1) if dr or dc]


def free(rolls):
    return {(r, c) for r, c in rolls if sum((r + dr, c + dc) in rolls for dr, dc in AROUND) < 4}


print("Part 1:", len(free(rolls)))

start = len(rolls)
while gone := free(rolls):
    rolls -= gone
print("Part 2:", start - len(rolls))
