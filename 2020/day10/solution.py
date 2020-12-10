with open("input.txt") as f:
    adapters = sorted(int(x) for x in f.read().split())

adapters = [0] + adapters + [adapters[-1] + 3]

ones = 0
threes = 0
for i in range(1, len(adapters)):
    diff = adapters[i] - adapters[i - 1]
    if diff == 1:
        ones += 1
    elif diff == 3:
        threes += 1

print("Part 1:", ones * threes)

# ways[x] = how many ways to reach adapter x
ways = {0: 1}
for a in adapters[1:]:
    ways[a] = ways.get(a - 1, 0) + ways.get(a - 2, 0) + ways.get(a - 3, 0)

print("Part 2:", ways[adapters[-1]])
