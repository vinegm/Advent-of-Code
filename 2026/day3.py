with open("input.txt") as f:
    data: list[str] = f.read().splitlines()

# mapped tree coords
trees: set[tuple[int, int]] = set()
for t1_row in range(len(data)):
    for t1_col in range(len(data[t1_row])):
        if data[t1_row][t1_col] == "#":
            trees.add((t1_row, t1_col))

part1: int = 0
for t1_row, t1_col in trees:
    for offset in range(1, len(data)):
        # Diagonal check
        if (t1_row + offset, t1_col + offset) not in trees:
            continue

        # Horizontal check
        if (t1_row, t1_col + offset) not in trees:
            continue

        # Vertical check
        if (t1_row + offset, t1_col) not in trees:
            continue

        part1 += 1

part2: int = 0
for t1_row, t1_col in trees:
    for t2_row, t2_col in trees:
        row_dist: int = t2_row - t1_row
        col_dist: int = t2_col - t1_col
        if row_dist < 1 or col_dist < 0:
            continue

        t1_rotated = (t1_row + col_dist, t1_col - row_dist)
        if not t1_rotated in trees:
            continue

        t2_rotated = (t2_row + col_dist, t2_col - row_dist)
        if not t2_rotated in trees:
            continue

        part2 += 1

print("Part 1:", part1)
print("Part 2:", part2)
