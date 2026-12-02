import sys


def main():
    with open(sys.argv[1], 'r') as f:
        content = f.read()

    print(f"Task 1 - actual distance: {route_length(content)}")
    print(f"Task 2 - max distance: {route_length_max(content)}")


def route_length(content):
    WAYPOINTS = {
            'r': 0,
            'o': 1,
            'y': 2,
            'g': 3,
            'b': 4,
            'v': 5
            }

    location = 0
    total = 0

    for c in content:
        if c not in "roygbv":
            continue

        if location == WAYPOINTS[c]:
            total += 6
        else:
            total += (WAYPOINTS[c] - location) % 6
            location = WAYPOINTS[c]

    return total


def route_length_max(content):
    occurences = {
            'r': 0,
            'o': 0,
            'y': 0,
            'g': 0,
            'b': 0,
            'v': 0
            }

    ORDERED_WAYPOINTS = "rvbgyo"  # inverse + starting with r

    for c in content:
        if c not in "roygbv":
            continue
        occurences[c] += 1

    total = 0

    if occurences['r'] > 0:
        total += 6  # the first travel

    curr = 0
    while curr < len(ORDERED_WAYPOINTS):
        if occurences[ORDERED_WAYPOINTS[curr]] > 0:
            total += 6 * (occurences[ORDERED_WAYPOINTS[curr]] - 1)

        for i in range(curr + 1, len(ORDERED_WAYPOINTS)):
            if occurences[ORDERED_WAYPOINTS[i]] == 0:
                continue
            total += 6 - (i - curr) # distance to a different color
            curr = i - 1
            break
        curr += 1

    return total


if __name__ == '__main__':
    main()
