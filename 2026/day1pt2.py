from collections import Counter

with open("/Users/jonah/Documents/code/python/AoC/2026/day1input.txt", "r") as f:
    lines = (line.strip() for line in f if line.strip())

    # Get all items sorted by count, then take the last 3 in reverse
    least_three = Counter(lines).most_common()[:-4:-1]

print(least_three)
# Example output: [('rarest_val', 1), ('second_rarest', 1), ('third_rarest', 2)]

# Extract just the values
least_three_values = [val for val, count in least_three]
print(int(least_three_values[0])*int(least_three_values[1])*int(least_three_values[2]))
