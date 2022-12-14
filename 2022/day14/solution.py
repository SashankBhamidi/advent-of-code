rock = set()
for line in open("input.txt").read().splitlines():
    points = [tuple(map(int, p.split(","))) for p in line.split(" -> ")]
    for (x1, y1), (x2, y2) in zip(points, points[1:]):
        for x in range(min(x1, x2), max(x1, x2) + 1):
            for y in range(min(y1, y2), max(y1, y2) + 1):
                rock.add((x, y))

floor = max(y for _, y in rock) + 2


def pour(has_floor):
    blocked = set(rock)
    count = 0
    while (500, 0) not in blocked:
        x, y = 500, 0
        while True:
            if y + 1 == floor:
                if not has_floor:
                    return count
                break
            for dx in (0, -1, 1):
                if (x + dx, y + 1) not in blocked:
                    x, y = x + dx, y + 1
                    break
            else:
                break
        blocked.add((x, y))
        count += 1
    return count


print("Part 1:", pour(False))
print("Part 2:", pour(True))
