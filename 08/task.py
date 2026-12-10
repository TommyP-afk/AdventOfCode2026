import sys
import math


def main():
    file = sys.argv[1]

    with open(file, 'r') as f:
        content = f.read().split()
        print(task(content[1], int(content[4]), int(content[7])))
        print(task(content[1], int(content[4]) + 100000000000000, int(content[7])))


def task(seed: str, password_start: int, password_length: int) -> str:
    res = ""

    for i in range(password_length):
        idx = password_start + i - 1
        n = None

        while idx >= len(seed):
            # using arithmetic sequence
            n = (-1 + math.isqrt(1 + 8*(idx - len(seed)))) // 2
            m = n + 1
            current_length = len(seed) + (m * (m + 1)) // 2
            idx = current_length - idx + n - 1

        res += seed[idx]
    return res

main()
