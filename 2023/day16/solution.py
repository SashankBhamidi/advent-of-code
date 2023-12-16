grid = open("input.txt").read().split()
R, C = len(grid), len(grid[0])


def energize(start):
    seen = set()
    stack = [start]
    while stack:
        r, c, dr, dc = stack.pop()
        r, c = r + dr, c + dc
        if not (0 <= r < R and 0 <= c < C) or (r, c, dr, dc) in seen:
            continue
        seen.add((r, c, dr, dc))
        ch = grid[r][c]
        if ch == "/":
            stack.append((r, c, -dc, -dr))
        elif ch == "\\":
            stack.append((r, c, dc, dr))
        elif ch == "|" and dc:
            stack += [(r, c, 1, 0), (r, c, -1, 0)]
        elif ch == "-" and dr:
            stack += [(r, c, 0, 1), (r, c, 0, -1)]
        else:
            stack.append((r, c, dr, dc))
    return len({(r, c) for r, c, _, _ in seen})


print("Part 1:", energize((0, -1, 0, 1)))
starts = ([(r, -1, 0, 1) for r in range(R)] + [(r, C, 0, -1) for r in range(R)]
          + [(-1, c, 1, 0) for c in range(C)] + [(R, c, -1, 0) for c in range(C)])
print("Part 2:", max(map(energize, starts)))
