import collections
import math

with open("day01_input.txt") as f:
    nums = list(map(int, f))

counted = collections.Counter(nums)
most = [n for n, _ in counted.most_common(3)]
print(f"Part 1: {math.prod(most)}")

least = [n for n, _ in counted.most_common()[-3:]]
print(f"Part 2: {math.prod(least)}")
