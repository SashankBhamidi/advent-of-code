from collections import Counter

COLORS = "roygbv"
prog = [COLORS.index(c) for c in open("input.txt").read().strip()]


def dist(a, b):
    # same colour = full lap
    return (b - a - 1) % 6 + 1


pos = total = 0
for c in prog:
    total += dist(pos, c)
    pos = c
print(total)

left = Counter(prog)
pos = total = 0
for _ in prog:
    c = max((c for c in left if left[c]), key=lambda c: dist(pos, c))
    total += dist(pos, c)
    left[c] -= 1
    pos = c
print(total)
