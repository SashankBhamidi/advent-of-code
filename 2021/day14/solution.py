from collections import Counter

with open("input.txt") as f:
    template, rules_part = f.read().strip().split("\n\n")

rules = dict(line.split(" -> ") for line in rules_part.splitlines())


def run(steps):
    # only track pair counts, the string gets way too long
    pairs = Counter(template[i:i + 2] for i in range(len(template) - 1))
    for _ in range(steps):
        new = Counter()
        for pair, n in pairs.items():
            mid = rules[pair]
            new[pair[0] + mid] += n
            new[mid + pair[1]] += n
        pairs = new
    letters = Counter()
    for pair, n in pairs.items():
        letters[pair[0]] += n
    letters[template[-1]] += 1
    return max(letters.values()) - min(letters.values())


print("Part 1:", run(10))
print("Part 2:", run(40))
