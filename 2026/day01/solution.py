from collections import Counter
from math import prod

counts = Counter(open("input.txt").read().split())

print(prod(int(i) for i, _ in counts.most_common(3)))
print(prod(int(i) for i, _ in counts.most_common()[-3:]))
