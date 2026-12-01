from collections import Counter

with open("/Users/jonah/Documents/code/python/AoC/2026/day1input.txt", "r") as f:
    lines = (line.strip() for line in f.readlines())
    top_three = Counter(lines).most_common(3)
print(top_three)
top_three_values = [val for val, count in top_three]
print(top_three_values)
print(int(top_three_values[0])*int(top_three_values[1])*int(top_three_values[2]))
