import re
from math import prod

p1 = p2 = 0
for line in open("input.txt").read().splitlines():
    game = int(re.match(r"Game (\d+)", line)[1])
    most = {"red": 0, "green": 0, "blue": 0}
    for n, colour in re.findall(r"(\d+) (\w+)", line):
        most[colour] = max(most[colour], int(n))
    if most["red"] <= 12 and most["green"] <= 13 and most["blue"] <= 14:
        p1 += game
    p2 += prod(most.values())

print("Part 1:", p1)
print("Part 2:", p2)
