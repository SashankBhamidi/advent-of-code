jets = open("input.txt").read().strip()
ROCKS = [
    [(0, 0), (1, 0), (2, 0), (3, 0)],
    [(1, 0), (0, 1), (1, 1), (2, 1), (1, 2)],
    [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)],
    [(0, 0), (0, 1), (0, 2), (0, 3)],
    [(0, 0), (1, 0), (0, 1), (1, 1)],
]


def tower(total):
    filled = set()
    top = 0
    j = 0
    seen = {}
    extra = 0
    n = 0
    while n < total:
        rock = ROCKS[n % 5]
        x, y = 2, top + 3
        while True:
            dx = 1 if jets[j] == ">" else -1
            j = (j + 1) % len(jets)
            if all(0 <= x + rx + dx < 7 and (x + rx + dx, y + ry) not in filled for rx, ry in rock):
                x += dx
            if all(y + ry - 1 >= 0 and (x + rx, y + ry - 1) not in filled for rx, ry in rock):
                y -= 1
            else:
                break
        for rx, ry in rock:
            filled.add((x + rx, y + ry))
            top = max(top, y + ry + 1)
        n += 1

        # look for a repeat: same rock, same jet, same shape of the top rows
        skyline = tuple(frozenset((cx, top - cy) for cx, cy in filled if top - cy <= 30))
        key = (n % 5, j, skyline)
        if key in seen and not extra:
            old_n, old_top = seen[key]
            cycle = n - old_n
            repeats = (total - n) // cycle
            n += repeats * cycle
            extra = repeats * (top - old_top)
        seen[key] = (n, top)
    return top + extra


print("Part 1:", tower(2022))
print("Part 2:", tower(1000000000000))
