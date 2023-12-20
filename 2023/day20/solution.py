from collections import deque
from math import lcm

modules = {}
for line in open("input.txt").read().splitlines():
    name, outs = line.split(" -> ")
    kind = name[0] if name[0] in "%&" else ""
    modules[name.lstrip("%&")] = (kind, outs.split(", "))

inputs = {m: [] for m in modules}
for m, (_, outs) in modules.items():
    for o in outs:
        inputs.setdefault(o, []).append(m)


def fresh():
    flip = {m: False for m, (k, _) in modules.items() if k == "%"}
    memory = {m: {i: False for i in inputs[m]} for m, (k, _) in modules.items() if k == "&"}
    return flip, memory


def press(flip, memory, watch=None):
    lows = highs = 0
    hit = set()
    queue = deque([("button", "broadcaster", False)])
    while queue:
        src, dst, high = queue.popleft()
        if high:
            highs += 1
        else:
            lows += 1
        if watch and dst == watch and high:
            hit.add(src)
        if dst not in modules:
            continue
        kind, outs = modules[dst]
        if kind == "%":
            if high:
                continue
            flip[dst] = not flip[dst]
            send = flip[dst]
        elif kind == "&":
            memory[dst][src] = high
            send = not all(memory[dst].values())
        else:
            send = high
        for o in outs:
            queue.append((dst, o, send))
    return lows, highs, hit


flip, memory = fresh()
lo = hi = 0
for _ in range(1000):
    a, b, _ = press(flip, memory)
    lo += a
    hi += b
print("Part 1:", lo * hi)

# rx is fed by one conjunction; find when each of its inputs first sends high
feeder = inputs["rx"][0]
first = {}
flip, memory = fresh()
n = 0
while len(first) < len(inputs[feeder]):
    n += 1
    _, _, hit = press(flip, memory, feeder)
    for h in hit:
        first.setdefault(h, n)
print("Part 2:", lcm(*first.values()))
