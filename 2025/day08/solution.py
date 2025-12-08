from collections import Counter
from itertools import combinations
from math import prod

boxes = [tuple(map(int, line.split(","))) for line in open("input.txt").read().split()]
pairs = sorted(combinations(range(len(boxes)), 2),
               key=lambda p: sum((a - b) ** 2 for a, b in zip(boxes[p[0]], boxes[p[1]])))

parent = list(range(len(boxes)))


def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


circuits = len(boxes)
for n, (a, b) in enumerate(pairs, 1):
    ra, rb = find(a), find(b)
    if ra != rb:
        parent[ra] = rb
        circuits -= 1
    if n == 1000:
        sizes = Counter(find(i) for i in range(len(boxes)))
        print("Part 1:", prod(sorted(sizes.values())[-3:]))
    if circuits == 1:
        print("Part 2:", boxes[a][0] * boxes[b][0])
        break
