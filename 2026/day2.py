with open("input.txt") as f:
    data: list[str] = list(f.read().strip())

pattern: str = "roygbv"
pattern_len: int = len(pattern)

# precompute the distance :<
distance = {}
for start, start_val in enumerate(pattern):
    for target, target_val in enumerate(pattern):
        forward_gap = (target - start - 1) % pattern_len
        distance[(start_val, target_val)] = forward_gap + 1


part1: int = 0
instructions: dict[str, int] = {} # for part 2
for char in data:
    at_position: str = pattern[part1 % pattern_len]
    part1 += distance[(at_position, char)]

    if char not in instructions:
        instructions[char] = 0

    instructions[char] += 1

part2: int = 0
for char in data:
    at_position: str = pattern[part2 % pattern_len]

    worst_case_distance: int = 0
    worst_possibility: str | None = None
    for possibility in pattern:
        # input has no green :O
        if instructions.get(possibility, 0) == 0:
            continue

        if distance[(at_position, possibility)] < worst_case_distance:
            continue

        worst_case_distance = distance[(at_position, possibility)]
        worst_possibility = possibility

    if worst_possibility is None:
        raise ValueError("something broke send help")

    instructions[worst_possibility] -= 1
    part2 += worst_case_distance

print("Part 1:", part1)
print("Part 2:", part2)
