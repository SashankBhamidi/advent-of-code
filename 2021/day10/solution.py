with open("input.txt") as f:
    lines = f.read().split()

pairs = {"(": ")", "[": "]", "{": "}", "<": ">"}
error_points = {")": 3, "]": 57, "}": 1197, ">": 25137}
close_points = {")": 1, "]": 2, "}": 3, ">": 4}

error_score = 0
completion_scores = []
for line in lines:
    stack = []
    corrupted = False
    for ch in line:
        if ch in pairs:
            stack.append(pairs[ch])
        elif ch != stack.pop():
            error_score += error_points[ch]
            corrupted = True
            break
    if not corrupted:
        score = 0
        for ch in reversed(stack):
            score = score * 5 + close_points[ch]
        completion_scores.append(score)

completion_scores.sort()
print("Part 1:", error_score)
print("Part 2:", completion_scores[len(completion_scores) // 2])
