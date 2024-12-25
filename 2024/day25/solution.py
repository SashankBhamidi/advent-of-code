schematics = [s.split() for s in open("input.txt").read().split("\n\n")]

locks, keys = [], []
for s in schematics:
    heights = [col.count("#") - 1 for col in zip(*s)]
    (locks if s[0] == "#####" else keys).append(heights)

print("Part 1:", sum(all(a + b <= 5 for a, b in zip(l, k)) for l in locks for k in keys))
