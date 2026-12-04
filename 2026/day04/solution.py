codes = open("input.txt").read().split()


def ok(code, p):
    for i in range(p):
        if len(set(code[i::p]) - {"?"}) > 1:
            return False
    return True


def shortest(code):
    p = 1
    while not ok(code, p):
        p += 1
    return p


print(sum(map(shortest, codes)))
print(shortest("".join(codes)))
