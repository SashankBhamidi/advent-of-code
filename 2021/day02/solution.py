with open("input.txt") as f:
    commands = [line.split() for line in f]

pos = depth = 0
for cmd, n in commands:
    n = int(n)
    if cmd == "forward":
        pos += n
    elif cmd == "down":
        depth += n
    else:
        depth -= n
print("Part 1:", pos * depth)

pos = depth = aim = 0
for cmd, n in commands:
    n = int(n)
    if cmd == "forward":
        pos += n
        depth += aim * n
    elif cmd == "down":
        aim += n
    else:
        aim -= n
print("Part 2:", pos * depth)
