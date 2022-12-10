x = 1
values = []  # x during each cycle
for line in open("input.txt").read().splitlines():
    values.append(x)
    if line.startswith("addx"):
        values.append(x)
        x += int(line.split()[1])

print("Part 1:", sum(c * values[c - 1] for c in range(20, 221, 40)))

print("Part 2:")
for row in range(6):
    print("".join("#" if abs(values[row * 40 + col] - col) <= 1 else " " for col in range(40)))
