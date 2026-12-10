import sys


def main():
    file = sys.argv[1]
    with open(file, 'r') as f:
        content = f.read().split()
        print(task1(content))


def task1(content):
    grid = [list(line) for line in content]

    changed = True
    while (changed):
        changed = False
        for r in range(len(grid)):
            for c in range(len(grid[r])):
                if grid[r][c] == ".":
                    if handle_tile(grid, r, c):
                        changed = True
    print_grid(grid)
    return calculate_print_time(grid)


def calculate_print_time(grid):
    total_time = 0
    base_time = {
            "|": 2,
            "-": 3,
            "F": 5,
            "7": 7,
            "L": 11,
            "J": 13
            }

    for r in range(len(grid)):
        for c in range(len(grid[r])):
            if grid[r][c] in "|-F7LJ":
                total_time += base_time[grid[r][c]] * (1 + r + 1000 * c)

    return total_time


def handle_tile(grid, r, c):
    pipes = list(get_possible_pipes(grid, r, c))
    if len(pipes) == 1:
        grid[r][c] = pipes[0]
        return True
    return False


def print_grid(grid):
    print("╔" + "═" * len(grid[0]) + "╗")
    for r in grid:
        print("║" + "".join(r) + "║")
    print("╚" + "═" * len(grid[0]) + "╝")
    print()


def get_neighbors(grid, r, c):
    cell = grid[r][c]
    match cell:
        case '-':
            return {(r, c-1), (r, c+1)}
        case '|':
            return {(r-1, c), (r+1, c)}
        case "F":
            return {(r+1, c), (r, c+1)}
        case "7":
            return {(r+1, c), (r, c-1)}
        case "L":
            return {(r-1, c), (r, c+1)}
        case "J":
            return {(r-1, c), (r, c-1)}
    assert False, f"{r} {c} {grid[r][c]}"


def get_possible_pipes(grid, r, c) -> set[str]:
    '''returns the set of all possible pipes'''
    possibilities = set("|-F7LJ")
    # check above
    if r > 0 and grid[r-1][c] not in "#JL-":
        # can (or must) connect to [r][c]
        if grid[r-1][c] != '.':
            possibilities.intersection_update(set('|JL'))
    else:
        possibilities.difference_update(set("|JL"))

    # check right
    if c < len(grid[r]) - 1 and grid[r][c+1] not in "#FL|":
        # can (or must) connect to [r][c]
        if grid[r][c+1] != '.':
            possibilities.intersection_update(set('-FL'))
    else:
        possibilities.difference_update(set("-FL"))

    # check below
    if r < len(grid) - 1 and grid[r+1][c] not in "#F7-":
        # can (or must) connect to [r][c]
        if grid[r+1][c] != '.':
            possibilities.intersection_update(set('|F7'))
    else:
        possibilities.difference_update(set("|F7"))

    # check left
    if c > 0 and grid[r][c-1] not in "#J7|":
        # can (or must) connect to [r][c]
        if grid[r][c-1] != '.':
            possibilities.intersection_update(set('-J7'))
    else:
        possibilities.difference_update(set("-J7"))
    return possibilities


main()

