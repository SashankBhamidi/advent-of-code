*shape_blocks, regions = open("input.txt").read().strip().split("\n\n")
cells = [block.count("#") for block in shape_blocks]

fits = unsure = 0
for line in regions.splitlines():
    size, counts = line.split(": ")
    w, h = map(int, size.split("x"))
    counts = list(map(int, counts.split()))
    needed = sum(c * n for c, n in zip(cells, counts))
    if (w // 3) * (h // 3) >= sum(counts):
        fits += 1  # every present gets its own 3x3 box
    elif needed > w * h:
        pass  # not even enough room for the cells
    else:
        unsure += 1

assert unsure == 0, "would need an actual packer"
print("Part 1:", fits)
