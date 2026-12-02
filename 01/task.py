import sys


def main():
    file = sys.argv[1]
    with open(file, 'r') as f:
        content = f.read().splitlines()

    while len(content) > 0 and not content[-1].isnumeric():
        content.pop()

    records = {}
    for line in content:
        records[line] = records.get(line, 0) + 1

    r, k = find_most_common(records)
    print(f"Most common IDs: {k}, multiplied: {r}")

    r, k = find_least_common(records)
    print(f"Most common IDs: {k}, multiplied: {r}")


def find_most_common(records):
    keys = []  # top3, unsorted
    vals = []  # top3, indexed same

    for k, v in records.items():
        if len(keys) < 3:
            keys.append(k)
            vals.append(v)
        elif v > min(vals):
            i = vals.index(min(vals))
            keys[i] = k
            vals[i] = v

    res = 1
    for k in keys:
        res *= int(k)

    return res, keys


def find_least_common(records):
    keys = []  # top3, unsorted
    vals = []  # top3, indexed same

    for k, v in records.items():
        if len(keys) < 3:
            keys.append(k)
            vals.append(v)
        elif v < max(vals):
            i = vals.index(max(vals))
            keys[i] = k
            vals[i] = v

    res = 1
    for k in keys:
        res *= int(k)

    return res, keys


if __name__ == '__main__':
    main()
