steps = open("input.txt").read().strip().split(",")


def h(s):
    v = 0
    for ch in s:
        v = (v + ord(ch)) * 17 % 256
    return v


print("Part 1:", sum(map(h, steps)))

boxes = [{} for _ in range(256)]  # dicts keep insertion order
for s in steps:
    if s.endswith("-"):
        label = s[:-1]
        boxes[h(label)].pop(label, None)
    else:
        label, f = s.split("=")
        boxes[h(label)][label] = int(f)

print("Part 2:", sum((b + 1) * (i + 1) * f for b, box in enumerate(boxes) for i, f in enumerate(box.values())))
