import re

buttons = re.findall(r"\[(.+?)\]", open("input.txt").read())


def press(b, n):
    if b == "bksp":
        return n // 10
    if b == "oct":
        return int(oct(n)[2:])
    if b[0] == "*":
        return n * int(b[1:])
    if b[0] == "/":
        return n // int(b[1:])
    if "->" in b:
        x, y = b.split("->")
        return int(str(n).replace(x, y))
    return int(b) if n == 0 else int(str(n) + b)


seen = cur = {0}
for _ in range(3):
    cur = {press(b, n) for n in cur for b in buttons}
    seen |= cur
print(sum(seen))

seen = {0}
todo = [0]
while todo:
    n = todo.pop()
    for b in buttons:
        m = press(b, n)
        if m < 10000 and m not in seen:
            seen.add(m)
            todo.append(m)
print(sum(seen))
