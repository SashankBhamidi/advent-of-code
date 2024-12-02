reports = [list(map(int, line.split())) for line in open("input.txt").read().splitlines()]


def safe(r):
    diffs = [b - a for a, b in zip(r, r[1:])]
    return all(1 <= d <= 3 for d in diffs) or all(-3 <= d <= -1 for d in diffs)


print("Part 1:", sum(map(safe, reports)))
print("Part 2:", sum(any(safe(r[:i] + r[i + 1:]) for i in range(len(r))) for r in reports))
