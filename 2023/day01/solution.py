import re

lines = open("input.txt").read().split()
WORDS = ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]


def calibration(line, words):
    pattern = r"(?=(\d" + ("|" + "|".join(WORDS) if words else "") + "))"
    found = re.findall(pattern, line)
    to_int = lambda s: int(s) if s.isdigit() else WORDS.index(s) + 1
    return 10 * to_int(found[0]) + to_int(found[-1])


print("Part 1:", sum(calibration(l, False) for l in lines))
print("Part 2:", sum(calibration(l, True) for l in lines))
