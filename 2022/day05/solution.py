import re

drawing, moves = open("input.txt").read().split("\n\n")
rows = drawing.splitlines()
count = len(rows[-1].split())


def read_stacks():
    stacks = [[] for _ in range(count)]
    for row in reversed(rows[:-1]):
        for i in range(count):
            pos = 1 + 4 * i
            if pos < len(row) and row[pos] != " ":
                stacks[i].append(row[pos])
    return stacks


steps = [tuple(map(int, re.findall(r"\d+", line))) for line in moves.splitlines()]

for part, reverse in ((1, True), (2, False)):
    stacks = read_stacks()
    for n, src, dst in steps:
        crates = stacks[src - 1][-n:]
        del stacks[src - 1][-n:]
        stacks[dst - 1] += crates[::-1] if reverse else crates
    print(f"Part {part}:", "".join(s[-1] for s in stacks))
