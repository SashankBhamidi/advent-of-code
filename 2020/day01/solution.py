with open("input.txt") as f:
    nums = [int(line) for line in f]

for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        if nums[i] + nums[j] == 2020:
            print("Part 1:", nums[i] * nums[j])

for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        for k in range(j + 1, len(nums)):
            if nums[i] + nums[j] + nums[k] == 2020:
                print("Part 2:", nums[i] * nums[j] * nums[k])
