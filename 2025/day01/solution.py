moves = [(1 if line[0] == "R" else -1, int(line[1:])) for line in open("input.txt").read().split()]

pos, p1, p2 = 50, 0, 0
for sign, n in moves:
    # clicks that land on 0 while turning: first hit after (dist to 0) clicks, then every 100
    first = (pos if sign < 0 else 100 - pos) or 100
    if n >= first:
        p2 += 1 + (n - first) // 100
    pos = (pos + sign * n) % 100
    p1 += pos == 0

print("Part 1:", p1)
print("Part 2:", p2)
