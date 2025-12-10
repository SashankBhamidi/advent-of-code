import re
from itertools import combinations

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

machines = []
for line in open("input.txt").read().splitlines():
    lights = [ch == "#" for ch in re.search(r"\[(.*)\]", line)[1]]
    buttons = [list(map(int, b.split(","))) for b in re.findall(r"\(([\d,]+)\)", line)]
    joltage = list(map(int, re.search(r"\{(.*)\}", line)[1].split(",")))
    machines.append((lights, buttons, joltage))


def fewest_toggles(lights, buttons):
    # pressing a button twice cancels out, so just try subsets from small to big
    target = sum(1 << i for i, on in enumerate(lights) if on)
    masks = [sum(1 << i for i in b) for b in buttons]
    for k in range(len(masks) + 1):
        for combo in combinations(masks, k):
            x = 0
            for m in combo:
                x ^= m
            if x == target:
                return k


def fewest_presses(buttons, joltage):
    # integer program: minimise total presses so each counter hits its target
    A = np.zeros((len(joltage), len(buttons)))
    for j, b in enumerate(buttons):
        for i in b:
            A[i, j] = 1
    res = milp(c=np.ones(len(buttons)), constraints=LinearConstraint(A, joltage, joltage),
               integrality=np.ones(len(buttons)), bounds=Bounds(0, np.inf))
    return round(res.fun)


print("Part 1:", sum(fewest_toggles(l, b) for l, b, _ in machines))
print("Part 2:", sum(fewest_presses(b, j) for _, b, j in machines))
