disk = list(map(int, open("input.txt").read().strip()))


def checksum(blocks):
    return sum(i * b for i, b in enumerate(blocks) if b is not None)


blocks = []
for i, n in enumerate(disk):
    blocks += [i // 2 if i % 2 == 0 else None] * n

lo, hi = 0, len(blocks) - 1
while lo < hi:
    if blocks[lo] is not None:
        lo += 1
    elif blocks[hi] is None:
        hi -= 1
    else:
        blocks[lo], blocks[hi] = blocks[hi], None
print("Part 1:", checksum(blocks))

# whole files: keep (start, length) lists for files and gaps
files, gaps = [], []
pos = 0
for i, n in enumerate(disk):
    (files if i % 2 == 0 else gaps).append([pos, n])
    pos += n

for fid in range(len(files) - 1, -1, -1):
    start, size = files[fid]
    for gap in gaps:
        if gap[0] >= start:
            break
        if gap[1] >= size:
            files[fid][0] = gap[0]
            gap[0] += size
            gap[1] -= size
            break

print("Part 2:", sum(fid * p for fid, (start, size) in enumerate(files) for p in range(start, start + size)))
