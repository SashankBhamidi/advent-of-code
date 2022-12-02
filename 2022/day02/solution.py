rounds = [line.split() for line in open("input.txt").read().splitlines()]

# 0 rock, 1 paper, 2 scissors. (me - them) % 3: 0 draw, 1 win, 2 loss
p1 = p2 = 0
for a, b in rounds:
    them = "ABC".index(a)
    me = "XYZ".index(b)
    p1 += me + 1 + 3 * ((me - them + 1) % 3)

    outcome = me  # X lose, Y draw, Z win
    me = (them + outcome - 1) % 3
    p2 += me + 1 + 3 * outcome

print("Part 1:", p1)
print("Part 2:", p2)
