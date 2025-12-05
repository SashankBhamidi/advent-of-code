ranges_txt, ids_txt = open("input.txt").read().split("\n\n")
ranges = sorted(tuple(map(int, line.split("-"))) for line in ranges_txt.split())
ids = list(map(int, ids_txt.split()))

print("Part 1:", sum(any(lo <= i <= hi for lo, hi in ranges) for i in ids))

merged = []
for lo, hi in ranges:
    if merged and lo <= merged[-1][1] + 1:
        merged[-1][1] = max(merged[-1][1], hi)
    else:
        merged.append([lo, hi])
print("Part 2:", sum(hi - lo + 1 for lo, hi in merged))
