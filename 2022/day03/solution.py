sacks = open("input.txt").read().split()


def priority(c):
    return ord(c) - 96 if c.islower() else ord(c) - 38


p1 = 0
for s in sacks:
    half = len(s) // 2
    (common,) = set(s[:half]) & set(s[half:])
    p1 += priority(common)

p2 = 0
for i in range(0, len(sacks), 3):
    (badge,) = set(sacks[i]) & set(sacks[i + 1]) & set(sacks[i + 2])
    p2 += priority(badge)

print("Part 1:", p1)
print("Part 2:", p2)
