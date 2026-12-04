import sys

def main():
    file = sys.argv[1]
    with open(file, 'r') as f:
        content = f.readlines()
        print(count_instructions(content))

COLORS = "roygbv"

def count_instructions(content):
    instructions = 0
    for line in content:
        instructions += get_min_instructions(line)

    return instructions


def get_min_instructions(line):
    instructions = [c for c in COLORS]
    # test 1 instruction
    for instr in instructions:
        for i in range(len(line)):
            if line[i] != '?' and line[i] != instr:
                break
        else:
            return 1

    # test longer instructions
    for _ in range(2, len(line) + 1):
        instructions = update_instructions(instructions)

        for instr in instructions:
            for i in range(len(line)):
                if line[i] != '?' and instr[i % len(line)] != line[i]:
                    break
            else:
                return len(instr)


def update_instructions(lst):
    result = []
    for el in lst:
        for c in COLORS:
            result.append(el + c)

    return result




main()