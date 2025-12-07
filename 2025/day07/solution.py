from collections import Counter

grid = open("input.txt").read().split()
beams = Counter({grid[0].index("S"): 1})  # column -> number of timelines
splits = 0
for row in grid[1:]:
    nxt = Counter()
    for c, n in beams.items():
        if row[c] == "^":
            splits += 1
            nxt[c - 1] += n
            nxt[c + 1] += n
        else:
            nxt[c] += n
    beams = nxt

print("Part 1:", splits)
print("Part 2:", sum(beams.values()))
