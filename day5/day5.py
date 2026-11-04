def load_ranges(filepath="./day5/data.txt"):
    result = []
    with open(filepath, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            a, b = line.split("-")
            result.append((int(a), int(b)))
    return result

def merge_ranges(ranges):
    """Return list of merged inclusive ranges as [(s,e), ...]."""
    if not ranges:
        return []
    ranges_sorted = sorted(ranges, key=lambda r: r[0])
    merged = []
    cur_s, cur_e = ranges_sorted[0]
    for s, e in ranges_sorted[1:]:
        # merge if overlapping or touching (s <= cur_e + 1)
        if s <= cur_e + 1:
            cur_e = max(cur_e, e)
        else:
            merged.append((cur_s, cur_e))
            cur_s, cur_e = s, e
    merged.append((cur_s, cur_e))
    return merged

def count_fresh(ranges):
    merged = merge_ranges(ranges)
    return sum(e - s + 1 for s, e in merged)

if __name__ == "__main__":
    ranges = load_ranges()
    print(count_fresh(ranges))
