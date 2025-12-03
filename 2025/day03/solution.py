banks = open("input.txt").read().split()


def best(bank, k):
    # greedy: take the biggest digit that still leaves room for the rest
    out, start = "", 0
    for left in range(k, 0, -1):
        window = bank[start:len(bank) - left + 1]
        d = max(window)
        start += window.index(d) + 1
        out += d
    return int(out)


print("Part 1:", sum(best(b, 2) for b in banks))
print("Part 2:", sum(best(b, 12) for b in banks))
