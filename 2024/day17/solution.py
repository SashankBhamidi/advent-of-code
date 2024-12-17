import re

nums = list(map(int, re.findall(r"\d+", open("input.txt").read())))
A, B, C, *prog = nums


def run(a, b=0, c=0):
    out = []
    ip = 0
    while ip < len(prog):
        op, arg = prog[ip], prog[ip + 1]
        combo = [0, 1, 2, 3, a, b, c][arg] if arg < 7 else None
        if op == 0:
            a >>= combo
        elif op == 1:
            b ^= arg
        elif op == 2:
            b = combo % 8
        elif op == 3 and a:
            ip = arg
            continue
        elif op == 4:
            b ^= c
        elif op == 5:
            out.append(combo % 8)
        elif op == 6:
            b = a >> combo
        elif op == 7:
            c = a >> combo
        ip += 2
    return out


print("Part 1:", ",".join(map(str, run(A, B, C))))

# the program eats a 3 bits at a time, so build A from the last output backwards
candidates = [0]
for i in range(len(prog) - 1, -1, -1):
    candidates = [a * 8 + d for a in candidates for d in range(8) if run(a * 8 + d) == prog[i:]]
print("Part 2:", min(candidates))
