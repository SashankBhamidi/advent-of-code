with open("input.txt") as f:
    groups = f.read().strip().split("\n\n")

part1 = 0
part2 = 0
for group in groups:
    people = group.split("\n")

    anyone = set()
    for person in people:
        for q in person:
            anyone.add(q)
    part1 += len(anyone)

    everyone = set(people[0])
    for person in people[1:]:
        everyone = everyone & set(person)
    part2 += len(everyone)

print("Part 1:", part1)
print("Part 2:", part2)
