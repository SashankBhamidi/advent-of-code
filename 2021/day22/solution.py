import re

steps = []
with open("input.txt") as f:
    for line in f:
        on = line.startswith("on")
        x1, x2, y1, y2, z1, z2 = map(int, re.findall(r"-?\d+", line))
        steps.append((on, (x1, x2, y1, y2, z1, z2)))


def overlap(a, b):
    box = (max(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), min(a[3], b[3]), max(a[4], b[4]), min(a[5], b[5]))
    if box[0] > box[1] or box[2] > box[3] or box[4] > box[5]:
        return None
    return box


def volume(b):
    return (b[1] - b[0] + 1) * (b[3] - b[2] + 1) * (b[5] - b[4] + 1)


def count_on(steps):
    # keep a list of signed boxes, cancel overlaps with negative boxes
    boxes = []
    for on, box in steps:
        new = []
        for sign, other in boxes:
            o = overlap(box, other)
            if o:
                new.append((-sign, o))
        if on:
            new.append((1, box))
        boxes += new
    return sum(sign * volume(b) for sign, b in boxes)


small = [(on, b) for on, b in steps if all(-50 <= v <= 50 for v in b)]
print("Part 1:", count_on(small))
print("Part 2:", count_on(steps))
