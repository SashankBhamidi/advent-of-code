with open("input.txt") as f:
    card_key, door_key = [int(x) for x in f.read().split()]

value = 1
loop_size = 0
while value != card_key:
    value = (value * 7) % 20201227
    loop_size += 1

key = 1
for _ in range(loop_size):
    key = (key * door_key) % 20201227

print("Part 1:", key)
