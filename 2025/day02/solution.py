import re

ranges = [tuple(map(int, r)) for r in re.findall(r"(\d+)-(\d+)", open("input.txt").read())]


def invalid(n, exactly_twice):
    s = str(n)
    if exactly_twice:
        return len(s) % 2 == 0 and s[:len(s) // 2] * 2 == s
    return any(len(s) % k == 0 and s[:len(s) // k] * k == s for k in range(2, len(s) + 1))


ids = [n for lo, hi in ranges for n in range(lo, hi + 1)]
print("Part 1:", sum(n for n in ids if invalid(n, True)))
print("Part 2:", sum(n for n in ids if invalid(n, False)))
