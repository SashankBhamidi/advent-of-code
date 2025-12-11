from functools import cache

graph = {}
for line in open("input.txt").read().splitlines():
    name, outs = line.split(": ")
    graph[name] = outs.split()


@cache
def paths(node, end):
    if node == end:
        return 1
    return sum(paths(n, end) for n in graph.get(node, []))


print("Part 1:", paths("you", "out"))
# the graph has no cycles, so either dac comes before fft or the other way round
print("Part 2:", paths("svr", "dac") * paths("dac", "fft") * paths("fft", "out")
      + paths("svr", "fft") * paths("fft", "dac") * paths("dac", "out"))
