from functools import cache

codes = open("input.txt").read().split()
NUM = {ch: (r, c) for r, row in enumerate(["789", "456", "123", " 0A"]) for c, ch in enumerate(row)}
DIR = {ch: (r, c) for r, row in enumerate([" ^A", "<v>"]) for c, ch in enumerate(row)}


def paths(pad, a, b):
    (r1, c1), (r2, c2) = pad[a], pad[b]
    vert = ("v" if r2 > r1 else "^") * abs(r2 - r1)
    horiz = (">" if c2 > c1 else "<") * abs(c2 - c1)
    gap = pad[" "]
    options = set()
    if (r1, c2) != gap:
        options.add(horiz + vert + "A")
    if (r2, c1) != gap:
        options.add(vert + horiz + "A")
    return options


@cache
def cost(seq, robots):
    # presses needed on the human keypad to make the robot type seq on a direction pad
    if robots == 0:
        return len(seq)
    total = 0
    for a, b in zip("A" + seq, seq):
        total += min(cost(p, robots - 1) for p in paths(DIR, a, b))
    return total


def complexity(code, robots):
    presses = sum(min(cost(p, robots) for p in paths(NUM, a, b)) for a, b in zip("A" + code, code))
    return presses * int(code[:-1])


print("Part 1:", sum(complexity(c, 2) for c in codes))
print("Part 2:", sum(complexity(c, 25) for c in codes))
