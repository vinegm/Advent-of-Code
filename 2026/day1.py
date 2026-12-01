with open("input.txt") as f:
    data = f.read().splitlines()

MAX_NUM_TOP: int = 3

top_values: set[str] = set()
count: dict[str, int] = {}
for value in data:
    seen: int = count.get(value, 0) + 1
    count[value] = seen

    if value in top_values:
        continue

    if len(top_values) < MAX_NUM_TOP:
        top_values.add(value)
        continue

    weakest = min(top_values, key=count.__getitem__)
    if seen > count[weakest]:
        top_values.remove(weakest)
        top_values.add(value)


part1: int = 1
for value in top_values:
    part1 *= int(value)

# I couldn't figure a clean way to do this in one pass :<
low_values: set[str] = set()
for value, seen in count.items():
    if len(low_values) < 3:
        low_values.add(value)
        continue

    strongest = max(low_values, key=count.__getitem__)
    if seen < count[strongest]:
        low_values.remove(strongest)
        low_values.add(value)

part2: int = 1
for value in low_values:
    part2 *= int(value)

print("Part 1:", part1)
print("Part 2:", part2)
