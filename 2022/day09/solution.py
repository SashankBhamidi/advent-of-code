moves = [(line[0], int(line[2:])) for line in open("input.txt").read().splitlines()]
DIRS = {"R": (1, 0), "L": (-1, 0), "U": (0, 1), "D": (0, -1)}


def sign(x):
    return (x > 0) - (x < 0)


def simulate(length):
    rope = [(0, 0)] * length
    seen = {(0, 0)}
    for d, n in moves:
        dx, dy = DIRS[d]
        for _ in range(n):
            rope[0] = (rope[0][0] + dx, rope[0][1] + dy)
            for i in range(1, length):
                hx, hy = rope[i - 1]
                tx, ty = rope[i]
                if abs(hx - tx) > 1 or abs(hy - ty) > 1:
                    rope[i] = (tx + sign(hx - tx), ty + sign(hy - ty))
            seen.add(rope[-1])
    return len(seen)


print("Part 1:", simulate(2))
print("Part 2:", simulate(10))
