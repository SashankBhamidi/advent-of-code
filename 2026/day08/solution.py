import re
from math import isqrt

text = open("input.txt").read()
seed = re.search(r"Seed: (\w+)", text)[1]
start = int(re.search(r"start: (\d+)", text)[1])
length = int(re.search(r"length: (\d+)", text)[1])
L0 = len(seed)


def letter(i):
    """0-indexed letter of the fully extended string, without building it"""
    while i >= L0:
        # after step n the string is L0 + n(n+1)/2 long; find the step that wrote index i
        j = i - L0
        n = (isqrt(8 * j + 1) - 1) // 2 + 1
        if n * (n - 1) // 2 > j:
            n -= 1
        k = j - n * (n - 1) // 2
        # step n appended s[n-1 : 2n-1] reversed
        i = 2 * n - 2 - k
    return seed[i]


def password(start):
    return "".join(letter(start - 1 + k) for k in range(length))


print("Part 1:", password(start))
print("Part 2:", password(start + 100000000000000))
