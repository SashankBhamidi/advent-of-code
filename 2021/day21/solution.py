from functools import lru_cache

with open("input.txt") as f:
    p1, p2 = [int(line.split()[-1]) for line in f]

pos = [p1, p2]
score = [0, 0]
rolls = 0
turn = 0
while max(score) < 1000:
    move = 3 * (rolls % 100) + 6  # three rolls in a row
    rolls += 3
    pos[turn] = (pos[turn] + move - 1) % 10 + 1
    score[turn] += pos[turn]
    turn = 1 - turn
print("Part 1:", min(score) * rolls)

# how many ways three dirac rolls add up to each total
splits = {}
for a in (1, 2, 3):
    for b in (1, 2, 3):
        for c in (1, 2, 3):
            splits[a + b + c] = splits.get(a + b + c, 0) + 1


@lru_cache(maxsize=None)
def wins(pos_a, score_a, pos_b, score_b):
    """wins for (player to move, other player)"""
    total_a = total_b = 0
    for move, ways in splits.items():
        new_pos = (pos_a + move - 1) % 10 + 1
        new_score = score_a + new_pos
        if new_score >= 21:
            total_a += ways
        else:
            b, a = wins(pos_b, score_b, new_pos, new_score)
            total_a += a * ways
            total_b += b * ways
    return total_a, total_b


print("Part 2:", max(wins(p1, 0, p2, 0)))
