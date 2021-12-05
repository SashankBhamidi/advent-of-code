from collections import Counter

lines = []
with open("input.txt") as f:
    for line in f:
        a, b = line.strip().split(" -> ")
        x1, y1 = map(int, a.split(","))
        x2, y2 = map(int, b.split(","))
        lines.append((x1, y1, x2, y2))


def sign(n):
    return (n > 0) - (n < 0)


def overlaps(diagonals):
    grid = Counter()
    for x1, y1, x2, y2 in lines:
        if x1 != x2 and y1 != y2 and not diagonals:
            continue
        dx, dy = sign(x2 - x1), sign(y2 - y1)
        steps = max(abs(x2 - x1), abs(y2 - y1))
        for i in range(steps + 1):
            grid[(x1 + dx * i, y1 + dy * i)] += 1
    return sum(1 for v in grid.values() if v > 1)


print("Part 1:", overlaps(False))
print("Part 2:", overlaps(True))
