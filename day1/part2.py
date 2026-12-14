from collections import Counter
import math

with open("../input.txt") as file:
    lines = [int(line) for line in file]

counts = Counter(lines)
least_common_3 = [ids for ids, count in counts.most_common()[-3:]]
result = math.prod(least_common_3)
print(result)