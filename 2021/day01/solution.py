with open("input.txt") as f:
    depths = [int(x) for x in f]

print("Part 1:", sum(1 for a, b in zip(depths, depths[1:]) if b > a))
# comparing windows of 3 is the same as comparing numbers 3 apart
print("Part 2:", sum(1 for a, b in zip(depths, depths[3:]) if b > a))
