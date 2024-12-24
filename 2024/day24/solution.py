init_txt, gates_txt = open("input.txt").read().split("\n\n")
wires = {}
for line in init_txt.splitlines():
    name, v = line.split(": ")
    wires[name] = int(v)

gates = []
for line in gates_txt.splitlines():
    a, op, b, _, out = line.split()
    gates.append((a, op, b, out))

todo = list(gates)
while todo:
    left = []
    for a, op, b, out in todo:
        if a in wires and b in wires:
            x, y = wires[a], wires[b]
            wires[out] = x & y if op == "AND" else x | y if op == "OR" else x ^ y
        else:
            left.append((a, op, b, out))
    todo = left

z = sorted((w for w in wires if w.startswith("z")), reverse=True)
print("Part 1:", int("".join(str(wires[w]) for w in z), 2))

# it's meant to be a ripple carry adder, so flag every gate that breaks the pattern
last_z = z[0]
feeds = {}
for a, op, b, out in gates:
    feeds.setdefault(a, set()).add(op)
    feeds.setdefault(b, set()).add(op)

wrong = set()
for a, op, b, out in gates:
    from_inputs = a[0] in "xy" and b[0] in "xy"
    first_bit = "x00" in (a, b)
    if out.startswith("z") and out != last_z and op != "XOR":
        wrong.add(out)
    if op == "XOR" and not from_inputs and not out.startswith("z"):
        wrong.add(out)
    if op == "XOR" and from_inputs and not first_bit and "XOR" not in feeds.get(out, ()):
        wrong.add(out)
    if op == "AND" and not first_bit and "OR" not in feeds.get(out, ()):
        wrong.add(out)

print("Part 2:", ",".join(sorted(wrong)))
