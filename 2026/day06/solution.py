from collections import defaultdict, deque

adj = defaultdict(set)
for line in open("input.txt").read().split():
    a, rest = line.split("-")
    for b in rest.split(","):
        adj[int(a)].add(int(b))
        adj[int(b)].add(int(a))


def bfs(start):
    dist = {start: 0}
    q = deque([start])
    while q:
        n = q.popleft()
        for m in adj[n]:
            if m not in dist:
                dist[m] = dist[n] + 1
                q.append(m)
    return dist


corners = [n for n in adj if len(adj[n]) == 2]
cd = [bfs(c) for c in corners]
print(next(n for n in adj if len({d[n] for d in cd}) == 1))

# grid coords from distance to two adjacent corners
da = cd[0]
side = max(da.values()) // 2
db = next(d for d in cd if d[corners[0]] == side)
grid = {n: ((da[n] + db[n] - side) // 2, (da[n] - db[n] + side) // 2) for n in adj}

want = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
for u in dirs:
    for v in dirs:
        if u[0] * v[0] + u[1] * v[1]:
            continue

        def at(n):
            r, c = grid[n]
            return u[0] * r + v[0] * c, u[1] * r + v[1] * c

        ox = want[1][0] - at(1)[0]
        oy = want[1][1] - at(1)[1]
        if all((at(n)[0] + ox, at(n)[1] + oy) == p for n, p in want.items()):
            x, y = at(2026)
            print(f"{x + ox},{y + oy}")
