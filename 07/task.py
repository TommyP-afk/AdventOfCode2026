import sys


def main():
    file = sys.argv[1]
    with open(file, 'r') as f:
        content = f.read().split('\n')
        print(task1(content))
        # task2 unfinished
        # print(task2(content))


def task1(content):
    instructions = parse_instructions(content)
    return calculate_coordinates(instructions, 'SHOVEL')


def task2(content):
    instructions = parse_instructions(content)
    return calculate_coordinates(instructions, 'X')


def calculate_coordinates(instructions: dict[str, str], input_str: str) \
        -> tuple[int, int]:
    instruction = instructions[input_str]

    parsed = parse_line(instruction)
    instruction_type = parsed[0]
    if instruction_type == 'a':
        return int(parsed[1]), int(parsed[2])

    if instruction_type == 'b':
        x1, y1 = calculate_coordinates(instructions, str(parsed[1]))
        x2, y2 = calculate_coordinates(instructions, str(parsed[2]))
        return (x1 + x2) // 2, (y1 + y2) // 2

    if instruction_type == 'f':
        coords1 = calculate_coordinates(instructions, str(parsed[1]))
        x, y = coords1
        return x + int(parsed[2]), y + int(parsed[3])
    assert False


def parse_line(instruction: str) -> list[str | int]:  # -> type, args...
    if instruction[0] == 'a':
        # type: 'at'
        parsed = instruction[3:].split(',')
        return ["a", int(parsed[0]), int(parsed[1])]

    elif instruction[0] == 'b':
        # type 'between'
        parsed = instruction[8:].split(' and ')
        return ["b", parsed[0], parsed[1]]

    else:
        # type 'from'
        parsed = instruction.split(' from ')
        parsed_coords = parsed[0].split(',')
        return ["f", parsed[1], int(parsed_coords[0]), int(parsed_coords[1])]


def parse_instructions(content):
    '''
    parses only to { LOCATION : rest }
    '''
    dictionary: dict[str, str] = {}
    for instr in content:
        split_instr = instr.split(' is ')
        if len(split_instr) == 2:  # LOCATION, rest
            dictionary[split_instr[0]] |= split_instr[1]
    return dictionary


main()
