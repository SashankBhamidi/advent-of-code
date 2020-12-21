with open("input.txt") as f:
    lines = f.read().splitlines()

foods = []
for line in lines:
    ingredients, allergens = line[:-1].split(" (contains ")
    foods.append((set(ingredients.split()), allergens.split(", ")))

# for each allergen, which ingredients could have it
could_be = {}
for ingredients, allergens in foods:
    for a in allergens:
        if a in could_be:
            could_be[a] = could_be[a] & ingredients
        else:
            could_be[a] = set(ingredients)

maybe_bad = set()
for s in could_be.values():
    maybe_bad |= s

count = 0
for ingredients, _ in foods:
    for i in ingredients:
        if i not in maybe_bad:
            count += 1
print("Part 1:", count)

dangerous = {}
while could_be:
    for a in list(could_be):
        if len(could_be[a]) == 1:
            ing = could_be[a].pop()
            dangerous[a] = ing
            del could_be[a]
            for other in could_be.values():
                other.discard(ing)

print("Part 2:", ",".join(dangerous[a] for a in sorted(dangerous)))
