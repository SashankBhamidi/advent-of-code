grid = open("input.txt").read().split()
start = next((r, row.index("S")) for r, row in enumerate(grid) if "S" in row)

# there's a single track, walk it and note each cell's position
track = [start]
prev = None
while grid[track[-1][0]][track[-1][1]] != "E":
    r, c = track[-1]
    for nxt in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
        if nxt != prev and grid[nxt[0]][nxt[1]] != "#":
            prev = (r, c)
            track.append(nxt)
            break


def cheats(max_len):
    count = 0
    for i, (r1, c1) in enumerate(track):
        for j in range(i + 100, len(track)):
            r2, c2 = track[j]
            d = abs(r1 - r2) + abs(c1 - c2)
            if d <= max_len and j - i - d >= 100:
                count += 1
    return count


print("Part 1:", cheats(2))
print("Part 2:", cheats(20))
