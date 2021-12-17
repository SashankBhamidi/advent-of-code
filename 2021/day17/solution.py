import re

with open("input.txt") as f:
    x1, x2, y1, y2 = map(int, re.findall(r"-?\d+", f.read()))


def hits(vx, vy):
    x = y = 0
    while x <= x2 and y >= y1:
        if x >= x1 and y <= y2:
            return True
        x += vx
        y += vy
        vx = max(vx - 1, 0)
        vy -= 1
    return False


# going up at vy comes back down at -vy-1, so the fastest is -y1-1
print("Part 1:", (-y1 - 1) * (-y1) // 2)

count = 0
for vx in range(1, x2 + 1):
    for vy in range(y1, -y1):
        if hits(vx, vy):
            count += 1
print("Part 2:", count)
