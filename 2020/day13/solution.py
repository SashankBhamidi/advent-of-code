with open("input.txt") as f:
    lines = f.read().split()

earliest = int(lines[0])
buses = lines[1].split(",")

best_wait = None
best_bus = None
for b in buses:
    if b == "x":
        continue
    b = int(b)
    wait = b - earliest % b
    if best_wait is None or wait < best_wait:
        best_wait = wait
        best_bus = b

print("Part 1:", best_wait * best_bus)

# took me forever. add buses one at a time, step by the product of the ones already lined up
t = 0
step = 1
for i, b in enumerate(buses):
    if b == "x":
        continue
    b = int(b)
    while (t + i) % b != 0:
        t += step
    step *= b

print("Part 2:", t)
