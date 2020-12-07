with open("input.txt") as f:
    lines = f.read().splitlines()

rules = {}
for line in lines:
    outer, inner = line.split(" bags contain ")
    rules[outer] = {}
    if inner == "no other bags.":
        continue
    for part in inner.split(", "):
        words = part.split()
        rules[outer][words[1] + " " + words[2]] = int(words[0])


def can_hold_gold(bag):
    for inside in rules[bag]:
        if inside == "shiny gold" or can_hold_gold(inside):
            return True
    return False


def count_inside(bag):
    total = 0
    for inside, n in rules[bag].items():
        total += n + n * count_inside(inside)
    return total


count = 0
for bag in rules:
    if can_hold_gold(bag):
        count += 1

print("Part 1:", count)
print("Part 2:", count_inside("shiny gold"))
