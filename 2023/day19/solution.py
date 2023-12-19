import re
from math import prod

flows_txt, parts_txt = open("input.txt").read().split("\n\n")
flows = {}
for line in flows_txt.split():
    name, rules = line[:-1].split("{")
    flows[name] = [r.split(":") for r in rules.split(",")]
parts = [dict(zip("xmas", map(int, re.findall(r"\d+", p)))) for p in parts_txt.split()]


def accepted(part):
    wf = "in"
    while wf not in "AR":
        for rule in flows[wf]:
            if len(rule) == 1 or eval(rule[0], {}, part):
                wf = rule[-1]
                break
    return wf == "A"


print("Part 1:", sum(sum(p.values()) for p in parts if accepted(p)))


def combos(wf, ranges):
    if wf == "R":
        return 0
    if wf == "A":
        return prod(hi - lo + 1 for lo, hi in ranges.values())
    total = 0
    for rule in flows[wf]:
        if len(rule) == 1:
            total += combos(rule[0], ranges)
            break
        cond, target = rule
        key, op, val = cond[0], cond[1], int(cond[2:])
        lo, hi = ranges[key]
        if op == "<":
            yes, no = (lo, min(hi, val - 1)), (max(lo, val), hi)
        else:
            yes, no = (max(lo, val + 1), hi), (lo, min(hi, val))
        if yes[0] <= yes[1]:
            total += combos(target, {**ranges, key: yes})
        if no[0] > no[1]:
            break
        ranges = {**ranges, key: no}
    return total


print("Part 2:", combos("in", {k: (1, 4000) for k in "xmas"}))
