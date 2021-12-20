with open("input.txt") as f:
    algo, img = f.read().strip().split("\n\n")

lit = {(r, c) for r, row in enumerate(img.splitlines()) for c, ch in enumerate(row) if ch == "#"}


def enhance(lit, outside, bounds):
    (r0, r1), (c0, c1) = bounds
    new = set()
    for r in range(r0 - 1, r1 + 2):
        for c in range(c0 - 1, c1 + 2):
            idx = 0
            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    rr, cc = r + dr, c + dc
                    if r0 <= rr <= r1 and c0 <= cc <= c1:
                        bit = (rr, cc) in lit
                    else:
                        bit = outside
                    idx = idx * 2 + bit
            if algo[idx] == "#":
                new.add((r, c))
    # the infinite background flips if algo[0] is '#'
    outside = algo[511 if outside else 0] == "#"
    return new, outside, ((r0 - 1, r1 + 1), (c0 - 1, c1 + 1))


rows = len(img.splitlines())
bounds = ((0, rows - 1), (0, rows - 1))
outside = False
for step in range(1, 51):
    lit, outside, bounds = enhance(lit, outside, bounds)
    if step == 2:
        print("Part 1:", len(lit))
print("Part 2:", len(lit))
