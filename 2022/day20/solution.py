nums = list(map(int, open("input.txt").read().split()))


def mix(key, rounds):
    values = [n * key for n in nums]
    order = list(range(len(values)))  # positions hold indexes into values
    for _ in range(rounds):
        for i, v in enumerate(values):
            pos = order.index(i)
            order.pop(pos)
            order.insert((pos + v) % len(order), i)
    mixed = [values[i] for i in order]
    zero = mixed.index(0)
    return sum(mixed[(zero + k) % len(mixed)] for k in (1000, 2000, 3000))


print("Part 1:", mix(1, 1))
print("Part 2:", mix(811589153, 10))
