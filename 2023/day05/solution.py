blocks = open("input.txt").read().strip().split("\n\n")
seeds = list(map(int, blocks[0].split()[1:]))
maps = [[tuple(map(int, line.split())) for line in b.splitlines()[1:]] for b in blocks[1:]]


def convert(ranges, mapping):
    # ranges are (start, end) half-open; split them along each mapping rule
    out = []
    while ranges:
        s, e = ranges.pop()
        for dst, src, n in mapping:
            lo, hi = max(s, src), min(e, src + n)
            if lo < hi:
                out.append((lo - src + dst, hi - src + dst))
                if s < lo:
                    ranges.append((s, lo))
                if hi < e:
                    ranges.append((hi, e))
                break
        else:
            out.append((s, e))
    return out


def lowest(ranges):
    for m in maps:
        ranges = convert(ranges, m)
    return min(s for s, _ in ranges)


print("Part 1:", lowest([(s, s + 1) for s in seeds]))
print("Part 2:", lowest([(seeds[i], seeds[i] + seeds[i + 1]) for i in range(0, len(seeds), 2)]))
