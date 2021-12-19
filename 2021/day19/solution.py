from itertools import permutations, product

with open("input.txt") as f:
    scanners = []
    for block in f.read().strip().split("\n\n"):
        scanners.append([tuple(map(int, line.split(","))) for line in block.splitlines()[1:]])


def rotations():
    # all 24 proper rotations: permute axes, flip signs, keep determinant +1
    result = []
    for perm in permutations(range(3)):
        parity = sum(1 for i in range(3) for j in range(i + 1, 3) if perm[i] > perm[j]) % 2
        for signs in product((1, -1), repeat=3):
            if (signs[0] * signs[1] * signs[2] == 1) == (parity == 0):
                result.append((perm, signs))
    return result


ROTS = rotations()


def rotate(p, rot):
    perm, signs = rot
    return tuple(p[perm[i]] * signs[i] for i in range(3))


def try_match(known, beacons):
    for rot in ROTS:
        turned = [rotate(b, rot) for b in beacons]
        counts = {}
        for k in known:
            for t in turned:
                off = (k[0] - t[0], k[1] - t[1], k[2] - t[2])
                counts[off] = counts.get(off, 0) + 1
                if counts[off] >= 12:
                    moved = {(t[0] + off[0], t[1] + off[1], t[2] + off[2]) for t in turned}
                    return moved, off
    return None


known = set(scanners[0])
positions = [(0, 0, 0)]
placed = [scanners[0]]
todo = list(range(1, len(scanners)))
done_pairs = set()
while todo:
    for i in todo:
        for j, ref in enumerate(placed):
            if (i, j) in done_pairs:
                continue
            done_pairs.add((i, j))
            res = try_match(ref, scanners[i])
            if res:
                beacons, off = res
                known |= beacons
                placed.append(list(beacons))
                positions.append(off)
                todo.remove(i)
                break
        else:
            continue
        break

print("Part 1:", len(known))
print("Part 2:", max(sum(abs(a[k] - b[k]) for k in range(3)) for a in positions for b in positions))
