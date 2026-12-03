import sys


def main():
    file = sys.argv[1]
    with open(file, 'r') as f:
        content = f.readlines()
        print(get_squares(content))


def get_squares(content):
    count = 0

    for ri, row in enumerate(content):
        for ci, char in enumerate(row):
            if char != '#':
                continue

            # ri, ci = top left corner coordinates

            for dri in range(0, len(content) - ri):
                for cri in range(1, len(content[ri]) - ci):

                    if dri == 0 and cri == 0:
                        continue

                    vr, vc = dri, cri  # vector
                    r, c = ri, ci  # coords

                    for _ in range(3):  # look for corners clockwise
                        if 0 > r + vr or r + vr > len(content) - 1 \
                            or 0 > c + vc or c + vc > len(content[r + vr]) - 1 \
                                or content[r + vr][c + vc] != '#':
                            break
                        r += vr
                        c += vc
                        vr, vc = -vc, vr
                    else:
                        count += 1

    return count


main()
