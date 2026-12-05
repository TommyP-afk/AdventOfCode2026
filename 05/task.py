import sys
import re


def main():
    file = sys.argv[1]
    with open(file, 'r') as f:
        content = f.read().split()
    print(task1(content))
    print(task2(content))


def task1(content) -> int:
    found: set[int] = {0}
    search_nums(content, found, 0, 3)
    return sum(found)


def task2(content) -> int:
    found: set[int] = {0}
    search_nums_infinite(content, found, [0])
    return sum(found)


def search_nums(operations: list[str], found: set[int],
                current: int, level: int) -> None:
    if level == 0:
        return

    for op in operations:
        new = execute_op(op, current)
        found.add(new)

        search_nums(operations, found, new,
                    level - 1)


def search_nums_infinite(operations: list[str], found: set[int],
                         current: list[int]) -> None:
    while current:
        new_l = []
        for el in current:
            for op in operations:
                new = execute_op(op, el)
                if new > 9999 or new in found:
                    continue

                found.add(new)
                new_l.append(new)

        current = new_l


def execute_op(op, arg: int) -> int:
    if op[0] == '[' and op[-1] == ']':
        op = op[1:-1]  # remove []

    if re.search("^[0-9]*$", op):
        return append_number(arg, int(op))

    elif re.search("^[*][0-9]*$", op):
        return multiply(arg, int(op[1:]))

    elif re.search("^[/][0-9]*$", op):
        return divide(arg, int(op[1:]))

    elif re.search("^[0-9]->[0-9]$", op):
        return transform(arg, int(op[0]), int(op[3]))

    elif re.search("^oct$", op):
        return to_oct(arg)

    elif re.search("^bksp$", op):
        return bksp(arg)

    assert False


def append_number(n: int, to_append: int) -> int:
    return 10*n + to_append


def multiply(n, m):
    return n * m


def divide(n, d):
    return n // d


def transform(n, from_n, to):
    res = 0
    i = 0
    while n > 9:
        last_digit = n % 10
        res += 10 ** i * last_digit if last_digit != from_n else to * 10 ** i
        n //= 10
        i += 1
    res += to * 10 ** i if n == from_n else n * 10 ** i
    return res


def to_oct(n):
    res = 0
    i = 0
    while n > 0:
        oct_digit = n % 8
        res += 10 ** i * oct_digit
        n //= 8
        i += 1
    return res


def bksp(n):
    return n // 10


main()