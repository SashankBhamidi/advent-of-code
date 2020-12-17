with open("input.txt") as f:
    lines = f.read().split()


def neighbours(cell):
    result = [()]
    for v in cell:
        result = [r + (v + d,) for r in result for d in (-1, 0, 1)]
    result.remove(cell)
    return result


def run(dims):
    active = set()
    for y, line in enumerate(lines):
        for x, ch in enumerate(line):
            if ch == "#":
                active.add((x, y) + (0,) * (dims - 2))

    for _ in range(6):
        counts = {}
        for cell in active:
            for n in neighbours(cell):
                counts[n] = counts.get(n, 0) + 1
        new = set()
        for cell, c in counts.items():
            if c == 3 or (c == 2 and cell in active):
                new.add(cell)
        active = new
    return len(active)


print("Part 1:", run(3))
print("Part 2:", run(4))
