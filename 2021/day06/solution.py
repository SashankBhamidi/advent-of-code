with open("input.txt") as f:
    fish = [int(x) for x in f.read().split(",")]

# just count how many fish have each timer value
counts = [0] * 9
for t in fish:
    counts[t] += 1


def simulate(counts, days):
    counts = counts[:]
    for _ in range(days):
        new = counts.pop(0)
        counts[6] += new
        counts.append(new)
    return sum(counts)


print("Part 1:", simulate(counts, 80))
print("Part 2:", simulate(counts, 256))
