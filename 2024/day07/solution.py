eqs = []
for line in open("input.txt").read().splitlines():
    target, nums = line.split(": ")
    eqs.append((int(target), list(map(int, nums.split()))))


def possible(target, nums, concat):
    # work backwards from the target, undoing the last operation
    *rest, last = nums
    if not rest:
        return target == last
    if target > last and possible(target - last, rest, concat):
        return True
    if target % last == 0 and possible(target // last, rest, concat):
        return True
    if concat:
        t, l = str(target), str(last)
        if len(t) > len(l) and t.endswith(l) and possible(int(t[:-len(l)]), rest, concat):
            return True
    return False


print("Part 1:", sum(t for t, n in eqs if possible(t, n, False)))
print("Part 2:", sum(t for t, n in eqs if possible(t, n, True)))
