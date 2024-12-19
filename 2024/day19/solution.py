from functools import cache

towels_txt, designs = open("input.txt").read().split("\n\n")
towels = towels_txt.split(", ")


@cache
def ways(design):
    if not design:
        return 1
    return sum(ways(design[len(t):]) for t in towels if design.startswith(t))


counts = [ways(d) for d in designs.split()]
print("Part 1:", sum(c > 0 for c in counts))
print("Part 2:", sum(counts))
