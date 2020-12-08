with open("input.txt") as f:
    program = []
    for line in f.read().splitlines():
        op, arg = line.split()
        program.append([op, int(arg)])


def run(program):
    acc = 0
    i = 0
    seen = set()
    while i < len(program):
        if i in seen:
            return False, acc
        seen.add(i)
        op, arg = program[i]
        if op == "acc":
            acc += arg
            i += 1
        elif op == "jmp":
            i += arg
        else:
            i += 1
    return True, acc


print("Part 1:", run(program)[1])

for i in range(len(program)):
    old = program[i][0]
    if old == "acc":
        continue
    program[i][0] = "nop" if old == "jmp" else "jmp"
    finished, acc = run(program)
    program[i][0] = old
    if finished:
        print("Part 2:", acc)
        break
