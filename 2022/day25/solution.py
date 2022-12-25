DIGITS = {"2": 2, "1": 1, "0": 0, "-": -1, "=": -2}


def to_int(s):
    n = 0
    for ch in s:
        n = n * 5 + DIGITS[ch]
    return n


def to_snafu(n):
    out = ""
    while n:
        n, r = divmod(n + 2, 5)
        out = "=-012"[r] + out
    return out


print("Part 1:", to_snafu(sum(to_int(line) for line in open("input.txt").read().split())))
