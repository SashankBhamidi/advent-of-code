with open("input.txt") as f:
    labels = [int(c) for c in f.read().strip()]


def play(cups, moves):
    # next_cup[x] is the cup clockwise of x (a linked list in an array)
    n = len(cups)
    next_cup = [0] * (n + 1)
    for i in range(n):
        next_cup[cups[i]] = cups[(i + 1) % n]

    current = cups[0]
    for _ in range(moves):
        p1 = next_cup[current]
        p2 = next_cup[p1]
        p3 = next_cup[p2]
        next_cup[current] = next_cup[p3]

        dest = current - 1
        if dest == 0:
            dest = n
        while dest in (p1, p2, p3):
            dest -= 1
            if dest == 0:
                dest = n

        next_cup[p3] = next_cup[dest]
        next_cup[dest] = p1
        current = next_cup[current]
    return next_cup


nxt = play(labels, 100)
result = ""
c = nxt[1]
while c != 1:
    result += str(c)
    c = nxt[c]
print("Part 1:", result)

big = labels + list(range(10, 1000001))
nxt = play(big, 10000000)
print("Part 2:", nxt[1] * nxt[nxt[1]])
