import re
from math import prod


def parse():
    monkeys = []
    for block in open("input.txt").read().split("\n\n"):
        lines = block.splitlines()
        monkeys.append({
            "items": list(map(int, re.findall(r"\d+", lines[1]))),
            "op": lines[2].split("= ")[1],
            "div": int(lines[3].split()[-1]),
            "yes": int(lines[4].split()[-1]),
            "no": int(lines[5].split()[-1]),
            "count": 0,
        })
    return monkeys


def run(rounds, relief):
    monkeys = parse()
    mod = prod(m["div"] for m in monkeys)
    for _ in range(rounds):
        for m in monkeys:
            for old in m["items"]:
                new = eval(m["op"])
                new = new // 3 if relief else new % mod
                target = m["yes"] if new % m["div"] == 0 else m["no"]
                monkeys[target]["items"].append(new)
            m["count"] += len(m["items"])
            m["items"] = []
    top = sorted(m["count"] for m in monkeys)
    return top[-1] * top[-2]


print("Part 1:", run(20, True))
print("Part 2:", run(10000, False))
