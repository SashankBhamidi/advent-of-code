with open("input.txt") as f:
    nums = [int(x) for x in f.read().split()]


def is_valid(i):
    for a in range(i - 25, i):
        for b in range(a + 1, i):
            if nums[a] + nums[b] == nums[i]:
                return True
    return False


for i in range(25, len(nums)):
    if not is_valid(i):
        target = nums[i]
        break

print("Part 1:", target)

for start in range(len(nums)):
    total = 0
    end = start
    while total < target:
        total += nums[end]
        end += 1
    if total == target and end - start > 1:
        part = nums[start:end]
        print("Part 2:", min(part) + max(part))
        break
