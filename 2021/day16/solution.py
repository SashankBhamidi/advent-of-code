from math import prod

with open("input.txt") as f:
    hexstr = f.read().strip()

bits = "".join(format(int(c, 16), "04b") for c in hexstr)
version_total = 0


def parse(i):
    """parse one packet starting at bit i, return (value, next index)"""
    global version_total
    version_total += int(bits[i:i + 3], 2)
    type_id = int(bits[i + 3:i + 6], 2)
    i += 6

    if type_id == 4:
        value = 0
        while True:
            group = bits[i:i + 5]
            value = value * 16 + int(group[1:], 2)
            i += 5
            if group[0] == "0":
                return value, i

    values = []
    if bits[i] == "0":
        length = int(bits[i + 1:i + 16], 2)
        i += 16
        end = i + length
        while i < end:
            v, i = parse(i)
            values.append(v)
    else:
        count = int(bits[i + 1:i + 12], 2)
        i += 12
        for _ in range(count):
            v, i = parse(i)
            values.append(v)

    if type_id == 0:
        result = sum(values)
    elif type_id == 1:
        result = prod(values)
    elif type_id == 2:
        result = min(values)
    elif type_id == 3:
        result = max(values)
    elif type_id == 5:
        result = int(values[0] > values[1])
    elif type_id == 6:
        result = int(values[0] < values[1])
    else:
        result = int(values[0] == values[1])
    return result, i


value, _ = parse(0)
print("Part 1:", version_total)
print("Part 2:", value)
