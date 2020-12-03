with open("input.txt") as f:
    grid = f.read().splitlines()

width = len(grid[0])


def count_trees(right, down):
    x = 0
    y = 0
    trees = 0
    while y < len(grid):
        if grid[y][x % width] == "#":
            trees += 1
        x += right
        y += down
    return trees


print("Part 1:", count_trees(3, 1))

answer = 1
for right, down in [(1, 1), (3, 1), (5, 1), (7, 1), (1, 2)]:
    answer *= count_trees(right, down)
print("Part 2:", answer)
