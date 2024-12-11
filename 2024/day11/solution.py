from collections import Counter

stones = Counter(map(int, open("input.txt").read().split()))


def blink(stones):
    new = Counter()
    for s, n in stones.items():
        if s == 0:
            new[1] += n
        elif len(str(s)) % 2 == 0:
            t = str(s)
            new[int(t[:len(t) // 2])] += n
            new[int(t[len(t) // 2:])] += n
        else:
            new[s * 2024] += n
    return new


for i in range(1, 76):
    stones = blink(stones)
    if i == 25:
        print("Part 1:", sum(stones.values()))
print("Part 2:", sum(stones.values()))
