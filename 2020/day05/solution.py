with open("input.txt") as f:
    passes = f.read().split()

ids = []
for p in passes:
    row = p[:7].replace("F", "0").replace("B", "1")
    col = p[7:].replace("L", "0").replace("R", "1")
    ids.append(int(row, 2) * 8 + int(col, 2))

print("Part 1:", max(ids))

ids.sort()
for i in range(len(ids) - 1):
    if ids[i + 1] - ids[i] == 2:
        print("Part 2:", ids[i] + 1)
