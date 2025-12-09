from collections import deque
from itertools import combinations

red = [tuple(map(int, line.split(","))) for line in open("input.txt").read().split()]

print("Part 1:", max((abs(x1 - x2) + 1) * (abs(y1 - y2) + 1) for (x1, y1), (x2, y2) in combinations(red, 2)))

# squash the coordinates so the polygon fits in a small grid (odd indices = real coords)
xs = sorted({x for x, _ in red})
ys = sorted({y for _, y in red})
cx = {x: 2 * i + 1 for i, x in enumerate(xs)}
cy = {y: 2 * i + 1 for i, y in enumerate(ys)}
W, H = 2 * len(xs) + 1, 2 * len(ys) + 1

wall = [[False] * H for _ in range(W)]
for (x1, y1), (x2, y2) in zip(red, red[1:] + red[:1]):
    a, b = sorted((cx[x1], cx[x2]))
    c, d = sorted((cy[y1], cy[y2]))
    for i in range(a, b + 1):
        for j in range(c, d + 1):
            wall[i][j] = True

outside = [[False] * H for _ in range(W)]
outside[0][0] = True
queue = deque([(0, 0)])
while queue:
    i, j = queue.popleft()
    for ni, nj in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
        if 0 <= ni < W and 0 <= nj < H and not outside[ni][nj] and not wall[ni][nj]:
            outside[ni][nj] = True
            queue.append((ni, nj))

# prefix sums of outside cells so each rectangle check is O(1)
pre = [[0] * (H + 1) for _ in range(W + 1)]
for i in range(W):
    for j in range(H):
        pre[i + 1][j + 1] = outside[i][j] + pre[i][j + 1] + pre[i + 1][j] - pre[i][j]


def clean(a, b, c, d):
    return pre[b + 1][d + 1] - pre[a][d + 1] - pre[b + 1][c] + pre[a][c] == 0


best = 0
for (x1, y1), (x2, y2) in combinations(red, 2):
    area = (abs(x1 - x2) + 1) * (abs(y1 - y2) + 1)
    if area > best:
        a, b = sorted((cx[x1], cx[x2]))
        c, d = sorted((cy[y1], cy[y2]))
        if clean(a, b, c, d):
            best = area
print("Part 2:", best)
