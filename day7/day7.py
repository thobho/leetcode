def load_lines(filepath="./day7/data.txt"):
    with open(filepath, "r") as f:
        return [line.strip() for line in f]

def simulate_beam(lines):
    total_splits = 0
    prev_state = list(lines[0])
    
    for row_idx in range(1, len(lines)):
        current_template = list(lines[row_idx])
        next_state = current_template[:]
        for idx, temp in enumerate(current_template):
            if prev_state[idx] == "S" or prev_state[idx] == "|":
                if temp == "^":
                    total_splits += 1
                    if idx > 0:
                        next_state[idx - 1] = "|"
                    if idx < len(current_template) - 1:
                        next_state[idx + 1] = "|"
                else:
                    next_state[idx] = "|"
        prev_state = next_state
    
    return total_splits

def solution(filepath="./day7/data.txt"):
    lines = load_lines(filepath)
    return simulate_beam(lines)

# Example usage:
if __name__ == "__main__":
    print("Total splits:", solution())
