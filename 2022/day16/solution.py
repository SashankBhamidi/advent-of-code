import re
from itertools import combinations

valves = {}
for line in open("input.txt").read().splitlines():
    name, *tunnels = re.findall(r"[A-Z]{2}", line)
    valves[name] = (int(re.search(r"\d+", line).group()), tunnels)

# shortest distances between the valves worth opening (floyd-warshall)
names = list(valves)
dist = {a: {b: 0 if a == b else 99 for b in names} for a in names}
for a in names:
    for b in valves[a][1]:
        dist[a][b] = 1
for k in names:
    for i in names:
        for j in names:
            dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])

useful = [v for v in names if valves[v][0] > 0]
bit = {v: 1 << i for i, v in enumerate(useful)}


def best_per_set(time):
    # best pressure for every set of opened valves, reachable in `time` minutes
    best = {}

    def go(pos, left, opened, total):
        best[opened] = max(best.get(opened, 0), total)
        for v in useful:
            if opened & bit[v]:
                continue
            t = left - dist[pos][v] - 1
            if t > 0:
                go(v, t, opened | bit[v], total + t * valves[v][0])

    go("AA", time, 0, 0)
    return best


print("Part 1:", max(best_per_set(30).values()))

best = best_per_set(26)
# me and the elephant open disjoint sets
items = sorted(best.items(), key=lambda kv: -kv[1])
answer = 0
for i, (a, pa) in enumerate(items):
    if pa * 2 < answer:
        break
    for b, pb in items[i:]:
        if pa + pb <= answer:
            break
        if not a & b:
            answer = pa + pb
print("Part 2:", answer)
