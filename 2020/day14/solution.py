with open("input.txt") as f:
    lines = f.read().splitlines()


def apply_mask(value, mask):
    bits = list(format(value, "036b"))
    for i in range(36):
        if mask[i] != "X":
            bits[i] = mask[i]
    return int("".join(bits), 2)


def all_addresses(addr, mask):
    bits = list(format(addr, "036b"))
    for i in range(36):
        if mask[i] == "1":
            bits[i] = "1"
        elif mask[i] == "X":
            bits[i] = "X"
    results = [""]
    for b in bits:
        if b == "X":
            results = [r + "0" for r in results] + [r + "1" for r in results]
        else:
            results = [r + b for r in results]
    return [int(r, 2) for r in results]


mem1 = {}
mem2 = {}
mask = ""
for line in lines:
    left, right = line.split(" = ")
    if left == "mask":
        mask = right
    else:
        addr = int(left[4:-1])
        value = int(right)
        mem1[addr] = apply_mask(value, mask)
        for a in all_addresses(addr, mask):
            mem2[a] = value

print("Part 1:", sum(mem1.values()))
print("Part 2:", sum(mem2.values()))
