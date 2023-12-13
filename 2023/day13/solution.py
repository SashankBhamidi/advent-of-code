patterns = [p.split() for p in open("input.txt").read().split("\n\n")]


def mirror(rows, smudges):
    for i in range(1, len(rows)):
        diff = sum(a != b for top, bot in zip(rows[i - 1::-1], rows[i:]) for a, b in zip(top, bot))
        if diff == smudges:
            return i
    return 0


def summary(smudges):
    total = 0
    for p in patterns:
        total += 100 * mirror(p, smudges) + mirror(list(zip(*p)), smudges)
    return total


print("Part 1:", summary(0))
print("Part 2:", summary(1))
