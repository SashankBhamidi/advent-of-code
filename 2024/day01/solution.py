from collections import Counter

nums = list(map(int, open("input.txt").read().split()))
left, right = sorted(nums[::2]), sorted(nums[1::2])

print("Part 1:", sum(abs(a - b) for a, b in zip(left, right)))
counts = Counter(right)
print("Part 2:", sum(a * counts[a] for a in left))
