lines = [line.split() for line in open("input.txt").read().splitlines()]
DIRS = {"R": (0, 1), "D": (1, 0), "L": (0, -1), "U": (-1, 0)}


def area(moves):
    r = c = 0
    shoelace = 0
    border = 0
    for d, n in moves:
        dr, dc = DIRS[d]
        nr, nc = r + dr * n, c + dc * n
        shoelace += r * nc - c * nr
        border += n
        r, c = nr, nc
    # pick's theorem: inside + border
    return abs(shoelace) // 2 + border // 2 + 1


print("Part 1:", area((d, int(n)) for d, n, _ in lines))
print("Part 2:", area(("RDLU"[int(h[-2])], int(h[2:-2], 16)) for _, _, h in lines))
