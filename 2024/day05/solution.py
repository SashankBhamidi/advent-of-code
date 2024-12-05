from functools import cmp_to_key

rules_txt, updates_txt = open("input.txt").read().split("\n\n")
rules = {tuple(line.split("|")) for line in rules_txt.split()}
updates = [line.split(",") for line in updates_txt.split()]

order = cmp_to_key(lambda a, b: -1 if (a, b) in rules else 1 if (b, a) in rules else 0)

p1 = p2 = 0
for u in updates:
    fixed = sorted(u, key=order)
    if fixed == u:
        p1 += int(u[len(u) // 2])
    else:
        p2 += int(fixed[len(fixed) // 2])

print("Part 1:", p1)
print("Part 2:", p2)
