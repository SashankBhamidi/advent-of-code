from math import lcm

lines = open("input.txt").read().split()
H, W = len(lines) - 2, len(lines[0]) - 2
storms = {">": set(), "<": set(), "^": set(), "v": set()}
for r, row in enumerate(lines[1:-1]):
    for c, ch in enumerate(row[1:-1]):
        if ch in storms:
            storms[ch].add((r, c))

start, goal = (-1, 0), (H, W - 1)


def free(r, c, t):
    if (r, c) in (start, goal):
        return True
    if not (0 <= r < H and 0 <= c < W):
        return False
    return ((r, (c - t) % W) not in storms[">"] and (r, (c + t) % W) not in storms["<"]
            and ((r + t) % H, c) not in storms["^"] and ((r - t) % H, c) not in storms["v"])


def travel(src, dst, t):
    now = {src}
    while dst not in now:
        t += 1
        nxt = set()
        for r, c in now:
            for nr, nc in ((r, c), (r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if free(nr, nc, t):
                    nxt.add((nr, nc))
        now = nxt
    return t


t1 = travel(start, goal, 0)
print("Part 1:", t1)
print("Part 2:", travel(start, goal, travel(goal, start, t1)))
