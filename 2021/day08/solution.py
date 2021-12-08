entries = []
with open("input.txt") as f:
    for line in f:
        patterns, output = line.split(" | ")
        entries.append((patterns.split(), output.split()))

print("Part 1:", sum(1 for _, out in entries for d in out if len(d) in (2, 3, 4, 7)))


def decode(patterns, output):
    p = [frozenset(x) for x in patterns]
    one = next(x for x in p if len(x) == 2)
    four = next(x for x in p if len(x) == 4)
    digits = {}
    for x in p:
        # tell digits apart by length and how much they share with 1 and 4
        key = (len(x), len(x & one), len(x & four))
        digits[x] = {
            (6, 2, 3): 0, (2, 2, 2): 1, (5, 1, 2): 2, (5, 2, 3): 3, (4, 2, 4): 4,
            (5, 1, 3): 5, (6, 1, 3): 6, (3, 2, 2): 7, (7, 2, 4): 8, (6, 2, 4): 9,
        }[key]
    return int("".join(str(digits[frozenset(o)]) for o in output))


print("Part 2:", sum(decode(p, o) for p, o in entries))
