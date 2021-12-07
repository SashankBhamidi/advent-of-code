with open("input.txt") as f:
    crabs = [int(x) for x in f.read().split(",")]

crabs.sort()
median = crabs[len(crabs) // 2]
print("Part 1:", sum(abs(c - median) for c in crabs))


def cost(target):
    total = 0
    for c in crabs:
        d = abs(c - target)
        total += d * (d + 1) // 2
    return total


print("Part 2:", min(cost(t) for t in range(min(crabs), max(crabs) + 1)))
