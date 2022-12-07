from collections import defaultdict

sizes = defaultdict(int)
path = []
for line in open("input.txt").read().splitlines():
    parts = line.split()
    if parts[0] == "$":
        if parts[1] == "cd":
            if parts[2] == "/":
                path = []
            elif parts[2] == "..":
                path.pop()
            else:
                path.append(parts[2])
    elif parts[0] != "dir":
        # add the file size to every folder up the chain
        for i in range(len(path) + 1):
            sizes[tuple(path[:i])] += int(parts[0])

print("Part 1:", sum(s for s in sizes.values() if s <= 100000))
need = sizes[()] - 40000000
print("Part 2:", min(s for s in sizes.values() if s >= need))
