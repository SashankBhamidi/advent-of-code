from functools import cache

rows = []
for line in open("input.txt").read().splitlines():
    springs, groups = line.split()
    rows.append((springs, tuple(map(int, groups.split(",")))))


@cache
def count(springs, groups):
    if not groups:
        return 0 if "#" in springs else 1
    if not springs:
        return 0
    ways = 0
    if springs[0] in ".?":
        ways += count(springs[1:], groups)
    g = groups[0]
    if springs[0] in "#?" and len(springs) >= g and "." not in springs[:g] and (len(springs) == g or springs[g] != "#"):
        ways += count(springs[g + 1:], groups[1:])
    return ways


print("Part 1:", sum(count(s, g) for s, g in rows))
print("Part 2:", sum(count("?".join([s] * 5), g * 5) for s, g in rows))
