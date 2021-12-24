# the program is 14 copies of the same block, only three numbers change.
# blocks with "div z 1" push a digit onto a base-26 stack, "div z 26" pops one,
# and z only ends at 0 if every pop matches: digit_j = digit_i + offset
with open("input.txt") as f:
    lines = f.read().splitlines()

blocks = [lines[i:i + 18] for i in range(0, len(lines), 18)]
pairs = []
stack = []
for i, block in enumerate(blocks):
    div = int(block[4].split()[2])
    a = int(block[5].split()[2])
    b = int(block[15].split()[2])
    if div == 1:
        stack.append((i, b))
    else:
        j, bj = stack.pop()
        pairs.append((j, i, bj + a))  # digit[i] = digit[j] + offset

biggest = [0] * 14
smallest = [0] * 14
for j, i, off in pairs:
    biggest[j] = min(9, 9 - off)
    biggest[i] = biggest[j] + off
    smallest[j] = max(1, 1 - off)
    smallest[i] = smallest[j] + off

print("Part 1:", "".join(map(str, biggest)))
print("Part 2:", "".join(map(str, smallest)))
