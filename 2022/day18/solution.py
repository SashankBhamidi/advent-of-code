from collections import deque

cubes = {tuple(map(int, line.split(","))) for line in open("input.txt").read().split()}
SIDES = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]


def around(c):
    return [(c[0] + dx, c[1] + dy, c[2] + dz) for dx, dy, dz in SIDES]


print("Part 1:", sum(n not in cubes for c in cubes for n in around(c)))

lo = min(min(c) for c in cubes) - 1
hi = max(max(c) for c in cubes) + 1
outside = {(lo, lo, lo)}
queue = deque(outside)
while queue:
    for n in around(queue.popleft()):
        if all(lo <= v <= hi for v in n) and n not in cubes and n not in outside:
            outside.add(n)
            queue.append(n)

print("Part 2:", sum(n in outside for c in cubes for n in around(c)))
