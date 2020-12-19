import re

with open("input.txt") as f:
    rules_part, messages_part = f.read().strip().split("\n\n")

rules = {}
for line in rules_part.splitlines():
    num, rule = line.split(": ")
    rules[num] = rule
messages = messages_part.splitlines()


def build(num):
    rule = rules[num]
    if rule.startswith('"'):
        return rule[1]
    options = []
    for option in rule.split(" | "):
        options.append("".join(build(n) for n in option.split()))
    return "(" + "|".join(options) + ")"


pattern = re.compile(build("0"))
print("Part 1:", sum(1 for m in messages if pattern.fullmatch(m)))

# 0 is "8 11", so now it's: 42 some number of times, then 31 fewer times than that
r42 = build("42")
r31 = build("31")
count = 0
for m in messages:
    for n in range(1, 10):
        p = "(" + r42 + ")+" + "(" + r42 + "){" + str(n) + "}(" + r31 + "){" + str(n) + "}"
        if re.fullmatch(p, m):
            count += 1
            break
print("Part 2:", count)
