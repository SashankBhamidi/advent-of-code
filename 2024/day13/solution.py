import re

machines = [list(map(int, re.findall(r"\d+", block))) for block in open("input.txt").read().split("\n\n")]


def tokens(ax, ay, bx, by, px, py):
    # two equations, two unknowns: cramer's rule, integers only
    det = ax * by - ay * bx
    a, ra = divmod(px * by - py * bx, det)
    b, rb = divmod(ax * py - ay * px, det)
    if ra or rb or a < 0 or b < 0:
        return 0
    return 3 * a + b


print("Part 1:", sum(tokens(*m) for m in machines))
big = 10000000000000
print("Part 2:", sum(tokens(*m[:4], m[4] + big, m[5] + big) for m in machines))
