from collections import defaultdict

net = defaultdict(set)
for line in open("input.txt").read().split():
    a, b = line.split("-")
    net[a].add(b)
    net[b].add(a)

triangles = {tuple(sorted((a, b, c))) for a in net for b in net[a] for c in net[a] & net[b]}
print("Part 1:", sum(any(x.startswith("t") for x in t) for t in triangles))


def bron_kerbosch(r, p, x, best):
    if not p and not x:
        if len(r) > len(best[0]):
            best[0] = r
        return
    for v in list(p):
        bron_kerbosch(r | {v}, p & net[v], x & net[v], best)
        p = p - {v}
        x = x | {v}


best = [set()]
bron_kerbosch(set(), set(net), set(), best)
print("Part 2:", ",".join(sorted(best[0])))
