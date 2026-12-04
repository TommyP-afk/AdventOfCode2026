import sys


def main():
    file = sys.argv[1]
    with open(file, 'r') as f:
        content = f.read().split()
        print(count_instructions(content))

        content = ["".join(content)]
        print(count_instructions(content))


COLORS = "roygbv"


def count_instructions(content):
    instructions = 0
    for line in content:
        instructions += count_min_instructions(line)

    return instructions


def count_min_instructions(line):
    for length in range(1, len(line) + 1):
        for start in range(length):
            candidates = set()
            for i in range(start, len(line), length):  # look for restrictions
                if line[i] != '?':                     # on indices i * start
                    candidates.add(line[i])

                if len(candidates) > 1:
                    break

            if len(candidates) > 1:  # contradiction
                break
        else:
            return length
    assert False


main()
