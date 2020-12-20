with open("input.txt") as f:
    blocks = f.read().strip().split("\n\n")

tiles = {}
for block in blocks:
    lines = block.splitlines()
    tile_id = int(lines[0][5:-1])
    tiles[tile_id] = lines[1:]


def get_edges(tile):
    top = tile[0]
    bottom = tile[-1]
    left = "".join(row[0] for row in tile)
    right = "".join(row[-1] for row in tile)
    return [top, right, bottom, left]


def rotate(tile):
    return ["".join(row[i] for row in reversed(tile)) for i in range(len(tile[0]))]


def flip(tile):
    return tile[::-1]


def all_orientations(tile):
    result = []
    for _ in range(4):
        result.append(tile)
        result.append(flip(tile))
        tile = rotate(tile)
    return result


# count how many times each edge (or its reverse) shows up
edge_count = {}
for tile in tiles.values():
    for e in get_edges(tile):
        key = min(e, e[::-1])
        edge_count[key] = edge_count.get(key, 0) + 1


def unmatched(tile):
    return sum(1 for e in get_edges(tile) if edge_count[min(e, e[::-1])] == 1)


corners = [tid for tid, tile in tiles.items() if unmatched(tile) == 2]
answer = 1
for c in corners:
    answer *= c
print("Part 1:", answer)

size = int(len(tiles) ** 0.5)
placed = [[None] * size for _ in range(size)]
used = set()

# put a corner in the top left, turned so the unmatched edges are on top and left
for t in all_orientations(tiles[corners[0]]):
    top, right, bottom, left = get_edges(t)
    if edge_count[min(top, top[::-1])] == 1 and edge_count[min(left, left[::-1])] == 1:
        placed[0][0] = t
        break
used.add(corners[0])

for r in range(size):
    for c in range(size):
        if r == 0 and c == 0:
            continue
        found = False
        for tid, tile in tiles.items():
            if tid in used:
                continue
            for t in all_orientations(tile):
                top, right, bottom, left = get_edges(t)
                if c > 0 and get_edges(placed[r][c - 1])[1] != left:
                    continue
                if r > 0 and get_edges(placed[r - 1][c])[2] != top:
                    continue
                placed[r][c] = t
                used.add(tid)
                found = True
                break
            if found:
                break

# glue everything together without the borders
image = []
for row in placed:
    for i in range(1, 9):
        image.append("".join(t[i][1:-1] for t in row))

monster = [
    "                  # ",
    "#    ##    ##    ###",
    " #  #  #  #  #  #   ",
]
monster_cells = []
for r in range(len(monster)):
    for c in range(len(monster[0])):
        if monster[r][c] == "#":
            monster_cells.append((r, c))

for img in all_orientations(image):
    monster_spots = set()
    for r in range(len(img) - len(monster) + 1):
        for c in range(len(img[0]) - len(monster[0]) + 1):
            if all(img[r + dr][c + dc] == "#" for dr, dc in monster_cells):
                for dr, dc in monster_cells:
                    monster_spots.add((r + dr, c + dc))
    if monster_spots:
        total = sum(row.count("#") for row in img)
        print("Part 2:", total - len(monster_spots))
        break
