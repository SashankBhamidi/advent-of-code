import networkx as nx

g = nx.Graph()
for line in open("input.txt").read().splitlines():
    a, rest = line.split(": ")
    for b in rest.split():
        g.add_edge(a, b)

g.remove_edges_from(nx.minimum_edge_cut(g))
a, b = nx.connected_components(g)
print("Part 1:", len(a) * len(b))
