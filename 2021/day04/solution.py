with open("input.txt") as f:
    parts = f.read().strip().split("\n\n")

draws = [int(x) for x in parts[0].split(",")]
boards = [[[int(x) for x in row.split()] for row in b.splitlines()] for b in parts[1:]]


def wins(board, marked):
    for row in board:
        if all(x in marked for x in row):
            return True
    for col in zip(*board):
        if all(x in marked for x in col):
            return True
    return False


marked = set()
done = set()
scores = []
for n in draws:
    marked.add(n)
    for i, b in enumerate(boards):
        if i not in done and wins(b, marked):
            done.add(i)
            unmarked = sum(x for row in b for x in row if x not in marked)
            scores.append(unmarked * n)

print("Part 1:", scores[0])
print("Part 2:", scores[-1])
