from collections import Counter

elves = {(r, c) for r, row in enumerate(open("input.txt").read().split()) for c, ch in enumerate(row) if ch == "#"}

CHECKS = [
    ((-1, 0), [(-1, -1), (-1, 0), (-1, 1)]),
    ((1, 0), [(1, -1), (1, 0), (1, 1)]),
    ((0, -1), [(-1, -1), (0, -1), (1, -1)]),
    ((0, 1), [(-1, 1), (0, 1), (1, 1)]),
]
ALL = [(dr, dc) for dr in (-1, 0, 1) for dc in (-1, 0, 1) if dr or dc]

rnd = 0
while True:
    proposals = {}
    for r, c in elves:
        if not any((r + dr, c + dc) in elves for dr, dc in ALL):
            continue
        for i in range(4):
            (mr, mc), look = CHECKS[(rnd + i) % 4]
            if not any((r + dr, c + dc) in elves for dr, dc in look):
                proposals[(r, c)] = (r + mr, c + mc)
                break
    counts = Counter(proposals.values())
    moved = False
    new = set()
    for e in elves:
        target = proposals.get(e)
        if target and counts[target] == 1:
            new.add(target)
            moved = True
        else:
            new.add(e)
    elves = new
    rnd += 1
    if rnd == 10:
        rows = [r for r, _ in elves]
        cols = [c for _, c in elves]
        print("Part 1:", (max(rows) - min(rows) + 1) * (max(cols) - min(cols) + 1) - len(elves))
    if not moved:
        print("Part 2:", rnd)
        break
