import re

program = []
for line in open("input.txt").read().splitlines():
    m = re.fullmatch(r"acc = (acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?", line)
    add, sub_from, cmp, limit = m[2], m[3], m[4], m[5]
    program.append((int(add) if add else None, int(sub_from) if sub_from else None, cmp, int(limit) if limit else None))


def run(acc):
    for add, sub_from, cmp, limit in program:
        if cmp == "<" and not acc < limit or cmp == ">" and not acc > limit:
            continue
        acc = acc + add if add is not None else sub_from - acc
    return acc


print("Part 1:", run(2026))

# part 2: there are way too many answers to list, so count them instead.
# keep "how many inputs end up at each acc value" as a piecewise constant function
# (list of (lo, hi, count) runs). each instruction only shifts or mirrors part of it
BIG = 10**30


def step(runs, add, sub_from, cmp, limit):
    if cmp == "<":
        hit = (-BIG, limit - 1)
    elif cmp == ">":
        hit = (limit + 1, BIG)
    else:
        hit = (-BIG, BIG)
    out = []
    for lo, hi, n in runs:
        a, b = max(lo, hit[0]), min(hi, hit[1])
        if a <= b:  # the instruction runs here
            out.append((a + add, b + add, n) if add is not None else (sub_from - b, sub_from - a, n))
        for a, b in ((lo, min(hi, hit[0] - 1)), (max(lo, hit[1] + 1), hi)):
            if a <= b:  # untouched
                out.append((a, b, n))
    # add up overlapping runs with a sweep
    events = {}
    for lo, hi, n in out:
        events[lo] = events.get(lo, 0) + n
        events[hi + 1] = events.get(hi + 1, 0) - n
    merged, total, prev = [], 0, None
    for x in sorted(events):
        if prev is not None and total:
            merged.append((prev, x - 1, total))
        total += events[x]
        prev = x
    return merged


runs = [(-BIG, BIG, 1)]
for ins in program:
    runs = step(runs, *ins)
print("Part 2:", next(n for lo, hi, n in runs if lo <= 2026 <= hi))
