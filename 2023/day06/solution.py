from math import isqrt, prod

times, dists = [line.split(":")[1] for line in open("input.txt").read().splitlines()]


def ways(t, d):
    # hold h: h * (t - h) > d. count integer h by brute force near the roots
    lo = (t - isqrt(t * t - 4 * d)) // 2
    while lo * (t - lo) <= d:
        lo += 1
    return t - 2 * lo + 1


print("Part 1:", prod(ways(int(t), int(d)) for t, d in zip(times.split(), dists.split())))
print("Part 2:", ways(int(times.replace(" ", "")), int(dists.replace(" ", ""))))
