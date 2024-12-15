grid_txt, moves = open("input.txt").read().split("\n\n")
moves = moves.replace("\n", "")
DIR = {"^": (-1, 0), "v": (1, 0), "<": (0, -1), ">": (0, 1)}


def run(rows):
    grid = {(r, c): ch for r, row in enumerate(rows) for c, ch in enumerate(row)}
    pos = next(p for p, ch in grid.items() if ch == "@")
    for m in moves:
        dr, dc = DIR[m]
        # collect everything that would move, wide boxes drag their other half along
        to_move = []
        frontier = [pos]
        blocked = False
        while frontier:
            nxt = []
            for r, c in frontier:
                if (r, c) in to_move:
                    continue
                to_move.append((r, c))
                t = (r + dr, c + dc)
                ch = grid[t]
                if ch == "#":
                    blocked = True
                    break
                if ch == "O":
                    nxt.append(t)
                elif ch == "[":
                    nxt += [t, (t[0], t[1] + 1)]
                elif ch == "]":
                    nxt += [t, (t[0], t[1] - 1)]
            if blocked:
                break
            frontier = nxt
        if blocked:
            continue
        saved = {p: grid[p] for p in to_move}
        for p in to_move:
            grid[p] = "."
        for (r, c), ch in saved.items():
            grid[(r + dr, c + dc)] = ch
        pos = (pos[0] + dr, pos[1] + dc)
    return sum(100 * r + c for (r, c), ch in grid.items() if ch in "O[")


rows = grid_txt.split()
print("Part 1:", run(rows))
wide = [row.replace("#", "##").replace("O", "[]").replace(".", "..").replace("@", "@.") for row in rows]
print("Part 2:", run(wide))
