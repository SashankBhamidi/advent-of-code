import json
from itertools import permutations

with open("input.txt") as f:
    numbers = [json.loads(line) for line in f]

# flatten each number into a list of [value, depth]


def flatten(n, depth=0):
    if isinstance(n, int):
        return [[n, depth]]
    return flatten(n[0], depth + 1) + flatten(n[1], depth + 1)


def reduce(n):
    while True:
        for i, (v, d) in enumerate(n):
            if d > 4:
                left, right = n[i][0], n[i + 1][0]
                if i > 0:
                    n[i - 1][0] += left
                if i + 2 < len(n):
                    n[i + 2][0] += right
                n[i:i + 2] = [[0, d - 1]]
                break
        else:
            for i, (v, d) in enumerate(n):
                if v >= 10:
                    n[i:i + 1] = [[v // 2, d + 1], [(v + 1) // 2, d + 1]]
                    break
            else:
                return n


def add(a, b):
    return reduce([[v, d + 1] for v, d in a + b])


def magnitude(n):
    n = [x[:] for x in n]
    while len(n) > 1:
        for i in range(len(n) - 1):
            if n[i][1] == n[i + 1][1]:
                n[i:i + 2] = [[3 * n[i][0] + 2 * n[i + 1][0], n[i][1] - 1]]
                break
    return n[0][0]


flat = [flatten(n) for n in numbers]
total = flat[0]
for n in flat[1:]:
    total = add(total, n)
print("Part 1:", magnitude(total))

best = max(magnitude(add([x[:] for x in a], [x[:] for x in b])) for a, b in permutations(flat, 2))
print("Part 2:", best)
