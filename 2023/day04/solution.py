cards = []
for line in open("input.txt").read().splitlines():
    winning, mine = line.split(":")[1].split("|")
    cards.append(len(set(winning.split()) & set(mine.split())))

print("Part 1:", sum(2 ** (m - 1) for m in cards if m))

copies = [1] * len(cards)
for i, m in enumerate(cards):
    for j in range(i + 1, i + 1 + m):
        copies[j] += copies[i]
print("Part 2:", sum(copies))
