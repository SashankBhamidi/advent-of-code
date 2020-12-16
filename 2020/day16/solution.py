with open("input.txt") as f:
    rules_part, mine_part, nearby_part = f.read().strip().split("\n\n")

rules = {}
for line in rules_part.splitlines():
    name, ranges = line.split(": ")
    r1, r2 = ranges.split(" or ")
    a, b = r1.split("-")
    c, d = r2.split("-")
    rules[name] = (int(a), int(b), int(c), int(d))

my_ticket = [int(x) for x in mine_part.splitlines()[1].split(",")]
nearby = [[int(x) for x in line.split(",")] for line in nearby_part.splitlines()[1:]]


def fits(value, rule):
    a, b, c, d = rule
    return a <= value <= b or c <= value <= d


def fits_any(value):
    for rule in rules.values():
        if fits(value, rule):
            return True
    return False


error_rate = 0
valid = []
for ticket in nearby:
    ok = True
    for v in ticket:
        if not fits_any(v):
            error_rate += v
            ok = False
    if ok:
        valid.append(ticket)

print("Part 1:", error_rate)

possible = {}
for name, rule in rules.items():
    possible[name] = set()
    for i in range(len(my_ticket)):
        if all(fits(t[i], rule) for t in valid):
            possible[name].add(i)

position = {}
while possible:
    for name in list(possible):
        if len(possible[name]) == 1:
            i = possible[name].pop()
            position[name] = i
            del possible[name]
            for other in possible.values():
                other.discard(i)

answer = 1
for name, i in position.items():
    if name.startswith("departure"):
        answer *= my_ticket[i]
print("Part 2:", answer)
