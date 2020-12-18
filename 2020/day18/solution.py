with open("input.txt") as f:
    lines = f.read().splitlines()


def tokenize(line):
    return list(line.replace("(", " ( ").replace(")", " ) ").split())


def evaluate(tokens, plus_first):
    # turn the tokens into a flat list, solving brackets first
    flat = []
    while tokens:
        t = tokens.pop(0)
        if t == "(":
            flat.append(evaluate(tokens, plus_first))
        elif t == ")":
            break
        elif t in "+*":
            flat.append(t)
        else:
            flat.append(int(t))

    if plus_first:
        # do all the + first
        i = 0
        while i < len(flat):
            if flat[i] == "+":
                flat[i - 1:i + 2] = [flat[i - 1] + flat[i + 1]]
            else:
                i += 1

    result = flat[0]
    for i in range(1, len(flat), 2):
        if flat[i] == "+":
            result += flat[i + 1]
        else:
            result *= flat[i + 1]
    return result


print("Part 1:", sum(evaluate(tokenize(l), False) for l in lines))
print("Part 2:", sum(evaluate(tokenize(l), True) for l in lines))
