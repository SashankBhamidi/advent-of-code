import json
from functools import cmp_to_key


def compare(a, b):
    if isinstance(a, int) and isinstance(b, int):
        return (a > b) - (a < b)
    if isinstance(a, int):
        a = [a]
    if isinstance(b, int):
        b = [b]
    for x, y in zip(a, b):
        res = compare(x, y)
        if res:
            return res
    return (len(a) > len(b)) - (len(a) < len(b))


packets = [json.loads(line) for line in open("input.txt").read().split()]
pairs = zip(packets[::2], packets[1::2])
print("Part 1:", sum(i for i, (a, b) in enumerate(pairs, 1) if compare(a, b) < 0))

packets += [[[2]], [[6]]]
packets.sort(key=cmp_to_key(compare))
print("Part 2:", (packets.index([[2]]) + 1) * (packets.index([[6]]) + 1))
