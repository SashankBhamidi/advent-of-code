from collections import Counter

hands = [(h, int(b)) for h, b in (line.split() for line in open("input.txt").read().splitlines())]


def strength(hand, jokers):
    order = "J23456789TQKA" if jokers else "23456789TJQKA"
    counts = Counter(hand)
    if jokers and hand != "JJJJJ":
        j = counts.pop("J", 0)
        counts[counts.most_common(1)[0][0]] += j
    shape = sorted(counts.values(), reverse=True)
    return shape, [order.index(c) for c in hand]


for part, jokers in ((1, False), (2, True)):
    ranked = sorted(hands, key=lambda hb: strength(hb[0], jokers))
    print(f"Part {part}:", sum(i * b for i, (_, b) in enumerate(ranked, 1)))
