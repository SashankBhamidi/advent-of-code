seqs = [list(map(int, line.split())) for line in open("input.txt").read().splitlines()]


def extrapolate(s):
    if not any(s):
        return 0
    return s[-1] + extrapolate([b - a for a, b in zip(s, s[1:])])


print("Part 1:", sum(extrapolate(s) for s in seqs))
print("Part 2:", sum(extrapolate(s[::-1]) for s in seqs))
