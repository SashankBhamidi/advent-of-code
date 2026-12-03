grid = open("input.txt").read().split()
trees = {(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "#"}

p1 = 0
for r, c1 in trees:
    for r2, c2 in trees:
        d = c2 - c1
        if r2 == r and d > 0 and (r + d, c1) in trees and (r + d, c2) in trees:
            p1 += 1
print(p1)

# rotate each edge 90deg to get the other two corners, every square gets hit 4 times
p2 = 0
for r1, c1 in trees:
    for r2, c2 in trees:
        if (r1, c1) == (r2, c2):
            continue
        dr, dc = r2 - r1, c2 - c1
        if (r1 - dc, c1 + dr) in trees and (r2 - dc, c2 + dr) in trees:
            p2 += 1
print(p2 // 4)
