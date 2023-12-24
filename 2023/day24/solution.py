import re
from fractions import Fraction
from itertools import combinations

stones = [tuple(map(int, re.findall(r"-?\d+", line))) for line in open("input.txt").read().splitlines()]

LO, HI = 200000000000000, 400000000000000
count = 0
for (x1, y1, _, vx1, vy1, _), (x2, y2, _, vx2, vy2, _) in combinations(stones, 2):
    det = vx1 * vy2 - vy1 * vx2
    if det == 0:
        continue
    t = ((x2 - x1) * vy2 - (y2 - y1) * vx2) / det
    s = ((x2 - x1) * vy1 - (y2 - y1) * vx1) / det
    if t >= 0 and s >= 0 and LO <= x1 + vx1 * t <= HI and LO <= y1 + vy1 * t <= HI:
        count += 1
print("Part 1:", count)


# rock (P, V) hits every stone: (Pi - P) x (Vi - V) = 0.
# subtracting two of these cancels the P x V term and leaves 3 linear equations
def cross_rows(a, b):
    pa, va = a[:3], a[3:]
    pb, vb = b[:3], b[3:]
    D = [pa[k] - pb[k] for k in range(3)]
    E = [va[k] - vb[k] for k in range(3)]
    cross = lambda u, v: [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]
    rhs = [x - y for x, y in zip(cross(pa, va), cross(pb, vb))]
    # unknowns Px Py Pz Vx Vy Vz; rows for P x E + D x V = rhs
    return [
        [0, E[2], -E[1], 0, -D[2], D[1], rhs[0]],
        [-E[2], 0, E[0], D[2], 0, -D[0], rhs[1]],
        [E[1], -E[0], 0, -D[1], D[0], 0, rhs[2]],
    ]


m = [[Fraction(x) for x in row] for row in cross_rows(stones[0], stones[1]) + cross_rows(stones[0], stones[2])]
for col in range(6):
    pivot = next(r for r in range(col, 6) if m[r][col] != 0)
    m[col], m[pivot] = m[pivot], m[col]
    for r in range(6):
        if r != col:
            f = m[r][col] / m[col][col]
            m[r] = [a - f * b for a, b in zip(m[r], m[col])]
pos = [m[i][6] / m[i][i] for i in range(3)]
print("Part 2:", int(sum(pos)))
