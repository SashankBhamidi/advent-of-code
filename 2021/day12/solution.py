from collections import defaultdict

caves = defaultdict(list)
with open("input.txt") as f:
    for line in f:
        a, b = line.strip().split("-")
        caves[a].append(b)
        caves[b].append(a)


def count_paths(cave, visited, used_twice):
    if cave == "end":
        return 1
    total = 0
    for nxt in caves[cave]:
        if nxt == "start":
            continue
        if nxt.islower() and nxt in visited:
            if used_twice:
                continue
            total += count_paths(nxt, visited, True)
        else:
            total += count_paths(nxt, visited | {nxt}, used_twice)
    return total


print("Part 1:", count_paths("start", {"start"}, True))
print("Part 2:", count_paths("start", {"start"}, False))
