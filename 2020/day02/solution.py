with open("input.txt") as f:
    lines = f.read().splitlines()

part1 = 0
part2 = 0
for line in lines:
    policy, password = line.split(": ")
    nums, letter = policy.split(" ")
    a, b = nums.split("-")
    a = int(a)
    b = int(b)

    count = password.count(letter)
    if count >= a and count <= b:
        part1 += 1

    first = password[a - 1] == letter
    second = password[b - 1] == letter
    if first != second:
        part2 += 1

print("Part 1:", part1)
print("Part 2:", part2)
