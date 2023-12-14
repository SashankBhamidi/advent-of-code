grid = tuple(open("input.txt").read().split())


def tilt_west(g):
    out = []
    for row in g:
        parts = row.split("#")
        out.append("#".join("".join(sorted(p, reverse=True)) for p in parts))
    return tuple(out)


def rotate(g):  # clockwise
    return tuple("".join(col) for col in zip(*g[::-1]))


def north_load(g):
    return sum(row.count("O") * (len(g) - r) for r, row in enumerate(g))


# tilting north = rotate so north is west, tilt, rotate back
north = rotate(tilt_west(rotate(rotate(rotate(grid)))))
print("Part 1:", north_load(north))


def cycle(g):
    for _ in range(4):
        g = rotate(tilt_west(rotate(rotate(rotate(g)))))  # tilt north
        g = rotate(g)  # next direction becomes north
    return g


seen = {}
g = grid
n = 0
target = 1000000000
while n < target:
    if g in seen:
        loop = n - seen[g]
        n += (target - n) // loop * loop
        seen = {}
    seen[g] = n
    if n < target:
        g = cycle(g)
        n += 1
print("Part 2:", north_load(g))
