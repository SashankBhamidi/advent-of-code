with open("input.txt") as f:
    p1, p2 = f.read().strip().split("\n\n")

deck1 = [int(x) for x in p1.splitlines()[1:]]
deck2 = [int(x) for x in p2.splitlines()[1:]]


def score(deck):
    total = 0
    for i, card in enumerate(reversed(deck)):
        total += card * (i + 1)
    return total


a = deck1[:]
b = deck2[:]
while a and b:
    x = a.pop(0)
    y = b.pop(0)
    if x > y:
        a += [x, y]
    else:
        b += [y, x]
print("Part 1:", score(a if a else b))


def recursive_combat(a, b):
    seen = set()
    while a and b:
        state = (tuple(a), tuple(b))
        if state in seen:
            return 1, a
        seen.add(state)
        x = a.pop(0)
        y = b.pop(0)
        if len(a) >= x and len(b) >= y:
            winner, _ = recursive_combat(a[:x], b[:y])
        elif x > y:
            winner = 1
        else:
            winner = 2
        if winner == 1:
            a += [x, y]
        else:
            b += [y, x]
    if a:
        return 1, a
    return 2, b


winner, deck = recursive_combat(deck1[:], deck2[:])
print("Part 2:", score(deck))
