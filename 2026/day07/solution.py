import re

import numpy as np

# every line is a linear equation on the locations, so solve them all at once.
# lots of names (FRG...) are never pinned down, but the ones we need still are.
names = {}
rows, rhs = [], []


def col(name):
    return names.setdefault(name, len(names))


for line in open("input.txt").read().splitlines():
    name, rest = line.split(" is ", 1)
    if m := re.fullmatch(r"at (-?\d+),(-?\d+)", rest):
        rows.append({col(name): 1})
        rhs.append((int(m[1]), int(m[2])))
    elif m := re.fullmatch(r"([+-]\d+),([+-]\d+) from (\w+)", rest):
        rows.append({col(name): 1, col(m[3]): -1})
        rhs.append((int(m[1]), int(m[2])))
    else:
        a, b = re.fullmatch(r"between (\w+) and (\w+)", rest).groups()
        rows.append({col(name): 2, col(a): -1, col(b): -1})
        rhs.append((0, 0))

A = np.zeros((len(rows), len(names)))
for i, row in enumerate(rows):
    for j, v in row.items():
        A[i, j] += v
solution = np.linalg.lstsq(A, np.array(rhs, float), rcond=None)[0]


def where(name):
    x, y = np.rint(solution[names[name]]).astype(int)
    return f"{x},{y}"


print("Part 1:", where("SHOVEL"))
print("Part 2:", where("X"))
