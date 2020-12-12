with open("input.txt") as f:
    moves = [(line[0], int(line[1:])) for line in f.read().split()]

# east, south, west, north
dirs = [(1, 0), (0, -1), (-1, 0), (0, 1)]
compass = {"E": (1, 0), "S": (0, -1), "W": (-1, 0), "N": (0, 1)}

x, y = 0, 0
facing = 0
for action, n in moves:
    if action in compass:
        x += compass[action][0] * n
        y += compass[action][1] * n
    elif action == "R":
        facing = (facing + n // 90) % 4
    elif action == "L":
        facing = (facing - n // 90) % 4
    elif action == "F":
        x += dirs[facing][0] * n
        y += dirs[facing][1] * n

print("Part 1:", abs(x) + abs(y))

x, y = 0, 0
wx, wy = 10, 1
for action, n in moves:
    if action in compass:
        wx += compass[action][0] * n
        wy += compass[action][1] * n
    elif action == "R":
        for _ in range(n // 90):
            wx, wy = wy, -wx
    elif action == "L":
        for _ in range(n // 90):
            wx, wy = -wy, wx
    elif action == "F":
        x += wx * n
        y += wy * n

print("Part 2:", abs(x) + abs(y))
