with open("input.txt") as f:
    data = f.read().split("\n\n")

passports = []
for block in data:
    p = {}
    for field in block.split():
        key, value = field.split(":")
        p[key] = value
    passports.append(p)

required = ["byr", "iyr", "eyr", "hgt", "hcl", "ecl", "pid"]


def has_fields(p):
    for key in required:
        if key not in p:
            return False
    return True


def is_valid(p):
    if not 1920 <= int(p["byr"]) <= 2002:
        return False
    if not 2010 <= int(p["iyr"]) <= 2020:
        return False
    if not 2020 <= int(p["eyr"]) <= 2030:
        return False

    hgt = p["hgt"]
    if hgt.endswith("cm"):
        if not 150 <= int(hgt[:-2]) <= 193:
            return False
    elif hgt.endswith("in"):
        if not 59 <= int(hgt[:-2]) <= 76:
            return False
    else:
        return False

    hcl = p["hcl"]
    if len(hcl) != 7 or hcl[0] != "#":
        return False
    for c in hcl[1:]:
        if c not in "0123456789abcdef":
            return False

    if p["ecl"] not in ["amb", "blu", "brn", "gry", "grn", "hzl", "oth"]:
        return False

    if len(p["pid"]) != 9 or not p["pid"].isdigit():
        return False

    return True


part1 = 0
part2 = 0
for p in passports:
    if has_fields(p):
        part1 += 1
        if is_valid(p):
            part2 += 1

print("Part 1:", part1)
print("Part 2:", part2)
