import re
from math import prod

robots = [tuple(map(int, re.findall(r"-?\d+", line))) for line in open("input.txt").read().splitlines()]
W, H = 101, 103


def positions(t):
    return [((x + vx * t) % W, (y + vy * t) % H) for x, y, vx, vy in robots]


def safety(t):
    quads = [0, 0, 0, 0]
    for x, y in positions(t):
        if x != W // 2 and y != H // 2:
            quads[(x > W // 2) + 2 * (y > H // 2)] += 1
    return prod(quads)


print("Part 1:", safety(100))
# the tree shows up when no two robots overlap
print("Part 2:", next(t for t in range(W * H) if len(set(positions(t))) == len(robots)))
