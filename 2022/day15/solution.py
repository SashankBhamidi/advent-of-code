import re

sensors = []
for line in open("input.txt").read().splitlines():
    sx, sy, bx, by = map(int, re.findall(r"-?\d+", line))
    sensors.append((sx, sy, abs(sx - bx) + abs(sy - by), (bx, by)))


def ranges_at(y):
    spans = []
    for sx, sy, d, _ in sensors:
        w = d - abs(sy - y)
        if w >= 0:
            spans.append((sx - w, sx + w))
    spans.sort()
    merged = []
    for lo, hi in spans:
        if merged and lo <= merged[-1][1] + 1:
            merged[-1][1] = max(merged[-1][1], hi)
        else:
            merged.append([lo, hi])
    return merged


Y = 2000000
covered = sum(hi - lo + 1 for lo, hi in ranges_at(Y))
beacons = {b for *_, b in sensors if b[1] == Y}
print("Part 1:", covered - len(beacons))

# brute force every row, merging ranges is quick enough
LIMIT = 4000000
for y in range(LIMIT + 1):
    spans = ranges_at(y)
    x = 0
    for lo, hi in spans:
        if lo > x:
            break
        x = max(x, hi + 1)
    if x <= LIMIT:
        print("Part 2:", x * 4000000 + y)
        break
