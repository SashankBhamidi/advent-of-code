import re
from math import lcm

steps, nodes = open("input.txt").read().split("\n\n")
graph = {a: (b, c) for a, b, c in re.findall(r"(\w+) = \((\w+), (\w+)\)", nodes)}


def walk(node, done):
    n = 0
    while not done(node):
        node = graph[node][steps[n % len(steps)] == "R"]
        n += 1
    return n


print("Part 1:", walk("AAA", lambda x: x == "ZZZ"))
# every ghost loops cleanly, so it's the lcm of each path length
print("Part 2:", lcm(*(walk(a, lambda x: x.endswith("Z")) for a in graph if a.endswith("A"))))
