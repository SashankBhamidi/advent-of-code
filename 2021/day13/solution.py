with open("input.txt") as f:
    dots_part, folds_part = f.read().strip().split("\n\n")

dots = set()
for line in dots_part.splitlines():
    x, y = line.split(",")
    dots.add((int(x), int(y)))

folds = []
for line in folds_part.splitlines():
    axis, n = line.split()[-1].split("=")
    folds.append((axis, int(n)))


def fold(dots, axis, n):
    new = set()
    for x, y in dots:
        if axis == "x" and x > n:
            x = 2 * n - x
        if axis == "y" and y > n:
            y = 2 * n - y
        new.add((x, y))
    return new


print("Part 1:", len(fold(dots, *folds[0])))

for axis, n in folds:
    dots = fold(dots, axis, n)

print("Part 2:")
for y in range(max(y for _, y in dots) + 1):
    print("".join("#" if (x, y) in dots else " " for x in range(max(x for x, _ in dots) + 1)))
