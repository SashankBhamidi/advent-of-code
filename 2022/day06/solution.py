signal = open("input.txt").read().strip()


def marker(n):
    for i in range(n, len(signal) + 1):
        if len(set(signal[i - n:i])) == n:
            return i


print("Part 1:", marker(4))
print("Part 2:", marker(14))
