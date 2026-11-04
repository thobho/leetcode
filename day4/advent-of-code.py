def load_data(path="./day-3/data.txt"):
    with open(path, "r") as f:
        return [line.strip() for line in f if line.strip()]


def find_number(sequence, n):

    def find_number_rec(sequence, n, acc):
        if n == 0:
            return sequence, n, acc

        relevant = sequence if n==1 else sequence[:-n+1]
        largest = -1
        largest_idx = len(relevant) - 1
        for idx, current in enumerate(relevant):
            if int(current) > int(largest):
                largest = current
                largest_idx = idx

        return find_number_rec(sequence[largest_idx+1:], n-1, acc + str(largest))
    _, _, acc = find_number_rec(sequence, n, "")
    return int(acc)

def part1():
    lines = load_data()
    return sum([find_number(l, 2) for l in lines])


def part2():
    lines = load_data()
    return sum([find_number(l, 12) for l in lines])




print(part2())