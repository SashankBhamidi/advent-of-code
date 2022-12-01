elves = sorted(sum(map(int, block.split())) for block in open("input.txt").read().split("\n\n"))

print("Part 1:", elves[-1])
print("Part 2:", sum(elves[-3:]))
