import re

memory = open("input.txt").read()

p1 = p2 = 0
enabled = True
for m in re.finditer(r"mul\((\d{1,3}),(\d{1,3})\)|do\(\)|don't\(\)", memory):
    if m[0] == "do()":
        enabled = True
    elif m[0] == "don't()":
        enabled = False
    else:
        product = int(m[1]) * int(m[2])
        p1 += product
        if enabled:
            p2 += product

print("Part 1:", p1)
print("Part 2:", p2)
