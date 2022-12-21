jobs = {}
for line in open("input.txt").read().splitlines():
    name, job = line.split(": ")
    jobs[name] = job.split()


def value(name):
    job = jobs[name]
    if len(job) == 1:
        return int(job[0])
    a, op, b = job
    a, b = value(a), value(b)
    return {"+": a + b, "-": a - b, "*": a * b, "/": a // b}[op]


print("Part 1:", value("root"))


def has_humn(name):
    if name == "humn":
        return True
    job = jobs[name]
    return len(job) == 3 and (has_humn(job[0]) or has_humn(job[2]))


def solve(name, target):
    # walk down towards humn, undoing each operation
    if name == "humn":
        return target
    a, op, b = jobs[name]
    if has_humn(a):
        other = value(b)
        new = {"+": target - other, "-": target + other, "*": target // other, "/": target * other}[op]
        return solve(a, new)
    other = value(a)
    new = {"+": target - other, "-": other - target, "*": target // other, "/": other // target}[op]
    return solve(b, new)


left, _, right = jobs["root"]
if has_humn(left):
    print("Part 2:", solve(left, value(right)))
else:
    print("Part 2:", solve(right, value(left)))
