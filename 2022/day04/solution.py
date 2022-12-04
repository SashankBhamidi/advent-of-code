import re

pairs = [list(map(int, re.findall(r"\d+", line))) for line in open("input.txt").read().splitlines()]

print("Part 1:", sum((a <= c and d <= b) or (c <= a and b <= d) for a, b, c, d in pairs))
print("Part 2:", sum(a <= d and c <= b for a, b, c, d in pairs))
