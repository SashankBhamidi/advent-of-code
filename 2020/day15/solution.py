with open("input.txt") as f:
    start = [int(x) for x in f.read().split(",")]


def play(turns):
    last_seen = {}
    for i, n in enumerate(start[:-1]):
        last_seen[n] = i
    current = start[-1]
    for turn in range(len(start) - 1, turns - 1):
        if current in last_seen:
            nxt = turn - last_seen[current]
        else:
            nxt = 0
        last_seen[current] = turn
        current = nxt
    return current


print("Part 1:", play(2020))
print("Part 2:", play(30000000))  # slow but it works
