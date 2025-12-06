from math import prod

lines = open("input.txt").read().rstrip("\n").split("\n")
width = max(map(len, lines))
lines = [l.ljust(width) for l in lines]
*rows, ops = lines

# split the sheet on columns that are blank all the way down
blocks, cur = [], []
for c in range(width):
    if all(l[c] == " " for l in lines):
        blocks.append(cur)
        cur = []
    else:
        cur.append(c)
blocks.append(cur)

p1 = p2 = 0
for cols in blocks:
    op = sum if "+" in "".join(ops[c] for c in cols) else prod
    across = [int("".join(r[c] for c in cols)) for r in rows]
    down = [int("".join(r[c] for r in rows)) for c in cols]
    p1 += op(across)
    p2 += op(down)

print("Part 1:", p1)
print("Part 2:", p2)
