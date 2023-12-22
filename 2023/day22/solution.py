bricks = []
for line in open("input.txt").read().splitlines():
    a, b = line.split("~")
    bricks.append(list(map(int, a.split(","))) + list(map(int, b.split(","))))
bricks.sort(key=lambda b: b[2])

height = {}
top_owner = {}
supports = [set() for _ in bricks]      # bricks resting on me
supported_by = [set() for _ in bricks]  # bricks I rest on
for i, (x1, y1, z1, x2, y2, z2) in enumerate(bricks):
    cells = [(x, y) for x in range(x1, x2 + 1) for y in range(y1, y2 + 1)]
    floor = max(height.get(c, 0) for c in cells)
    for c in cells:
        if height.get(c, 0) == floor and c in top_owner:
            supported_by[i].add(top_owner[c])
    new_top = floor + (z2 - z1) + 1
    for c in cells:
        height[c] = new_top
        top_owner[c] = i
    for j in supported_by[i]:
        supports[j].add(i)

safe = sum(all(len(supported_by[k]) > 1 for k in supports[i]) for i in range(len(bricks)))
print("Part 1:", safe)

total = 0
for i in range(len(bricks)):
    falling = {i}
    queue = list(supports[i])
    while queue:
        k = queue.pop(0)
        if k not in falling and supported_by[k] <= falling:
            falling.add(k)
            queue += supports[k]
    total += len(falling) - 1
print("Part 2:", total)
