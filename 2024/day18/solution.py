from collections import deque

drops = [tuple(map(int, line.split(","))) for line in open("input.txt").read().split()]
N = 70


def shortest(walls):
    dist = {(0, 0): 0}
    queue = deque([(0, 0)])
    while queue:
        x, y = queue.popleft()
        if (x, y) == (N, N):
            return dist[(x, y)]
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= nx <= N and 0 <= ny <= N and (nx, ny) not in walls and (nx, ny) not in dist:
                dist[(nx, ny)] = dist[(x, y)] + 1
                queue.append((nx, ny))
    return None


print("Part 1:", shortest(set(drops[:1024])))

lo, hi = 1024, len(drops)
while lo < hi:
    mid = (lo + hi) // 2
    if shortest(set(drops[:mid + 1])) is None:
        hi = mid
    else:
        lo = mid + 1
print("Part 2:", "%d,%d" % drops[lo])
