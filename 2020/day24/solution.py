with open("input.txt") as f:
    lines = f.read().split()

# doubled x so the hex grid fits on integer coords
moves = {"e": (2, 0), "w": (-2, 0), "ne": (1, 1), "nw": (-1, 1), "se": (1, -1), "sw": (-1, -1)}

black = set()
for line in lines:
    x, y = 0, 0
    i = 0
    while i < len(line):
        if line[i] in "ns":
            step = line[i:i + 2]
            i += 2
        else:
            step = line[i]
            i += 1
        x += moves[step][0]
        y += moves[step][1]
    if (x, y) in black:
        black.remove((x, y))
    else:
        black.add((x, y))

print("Part 1:", len(black))

for day in range(100):
    counts = {}
    for x, y in black:
        for dx, dy in moves.values():
            key = (x + dx, y + dy)
            counts[key] = counts.get(key, 0) + 1
    new_black = set()
    for tile, c in counts.items():
        if tile in black and c in (1, 2):
            new_black.add(tile)
        elif tile not in black and c == 2:
            new_black.add(tile)
    black = new_black

print("Part 2:", len(black))
