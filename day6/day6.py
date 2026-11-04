def solve_cephalopod_math(path="./day6/data.txt"):
    # Read grid of characters
    rows = [list(line.rstrip("\n")) for line in open(path)]
    height = len(rows)
    width = max(len(row) for row in rows)

    # Normalize row lengths
    for row in rows:
        row.extend([" "] * (width - len(row)))

    # Identify column groups (separated by blank columns)
    groups = []
    current = []

    for col in range(width):
        column_cells = [rows[r][col] for r in range(height)]
        is_blank = all(c == " " for c in column_cells)

        if is_blank:
            if current:
                groups.append(current)
                current = []
        else:
            current.append(col)

    if current:
        groups.append(current)

    # Process groups right-to-left
    total = 0

    for group in reversed(groups):
        # operator is in bottom row of each column (all the same)
        op = rows[-1][group[0]].strip()

        numbers = []

        for col in group:
            digits = [rows[r][col] for r in range(height-1)]  # all but bottom row
            digits = "".join(d for d in digits if d != " ")   # remove blanks
            if digits:
                numbers.append(int(digits))

        if op == "+":
            result = sum(numbers)
        elif op == "*":
            result = 1
            for n in numbers:
                result *= n
        else:
            raise ValueError(f"Unknown operator: {op}")

        total += result

    return total


print(solve_cephalopod_math())
