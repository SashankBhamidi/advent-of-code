from collections import defaultdict

seeds = list(map(int, open("input.txt").read().split()))


def step(n):
    n = (n ^ (n << 6)) & 0xFFFFFF
    n = (n ^ (n >> 5)) & 0xFFFFFF
    return (n ^ (n << 11)) & 0xFFFFFF


p1 = 0
bananas = defaultdict(int)
for n in seeds:
    prices = [n % 10]
    for _ in range(2000):
        n = step(n)
        prices.append(n % 10)
    p1 += n
    seen = set()
    for i in range(4, len(prices)):
        key = tuple(prices[j] - prices[j - 1] for j in range(i - 3, i + 1))
        if key not in seen:
            seen.add(key)
            bananas[key] += prices[i]

print("Part 1:", p1)
print("Part 2:", max(bananas.values()))
