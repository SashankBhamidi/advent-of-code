with open("input.txt") as f:
    nums = f.read().split()

width = len(nums[0])


def most_common(values, i):
    ones = sum(1 for v in values if v[i] == "1")
    return "1" if ones >= len(values) - ones else "0"


gamma = "".join(most_common(nums, i) for i in range(width))
epsilon = "".join("1" if c == "0" else "0" for c in gamma)
print("Part 1:", int(gamma, 2) * int(epsilon, 2))


def rating(keep_most):
    values = nums[:]
    i = 0
    while len(values) > 1:
        common = most_common(values, i)
        if keep_most:
            values = [v for v in values if v[i] == common]
        else:
            values = [v for v in values if v[i] != common]
        i += 1
    return int(values[0], 2)


print("Part 2:", rating(True) * rating(False))
