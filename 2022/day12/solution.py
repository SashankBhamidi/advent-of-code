from collections import deque

grid = open("input.txt").read().split()
height = {}
for r, row in enumerate(grid):
    for c, ch in enumerate(row):
        if ch == "S":
            start, ch = (r, c), "a"
        elif ch == "E":
            end, ch = (r, c), "z"
        height[(r, c)] = ord(ch)

# search backwards from E so part 2 is free
dist = {end: 0}
queue = deque([end])
while queue:
    r, c = queue.popleft()
    for nxt in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
        if nxt in height and nxt not in dist and height[(r, c)] - height[nxt] <= 1:
            dist[nxt] = dist[(r, c)] + 1
            queue.append(nxt)

print("Part 1:", dist[start])
print("Part 2:", min(d for p, d in dist.items() if height[p] == ord("a")))
