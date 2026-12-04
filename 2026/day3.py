#!/usr/bin/env python3

import sys


def count_squares(b: list[str], x: int, y: int, i: int, max_j: int) -> int:
    count = 0
    if y + i >= len(b):
        return count
    for j in range(0, max_j):
        if (
            b[y][x + j] == "#" and
            b[y + j][x + i] == "#" and
            b[y + i][x + i - j] == "#" and
            b[y + i - j][x] == "#"
        ):
            count += 1
    return count


def count_all(b: list[str], rotated: bool) -> int:
    count = 0
    for y in range(len(b) - 1):
        for x in range(len(b[0]) - 1):
            for i in range(1, len(b[0]) - x):
                count += count_squares(b, x, y, i, i if rotated else 1)
    return count


def main():
    with open(sys.argv[1], "r") as f:
        b = f.read().splitlines()

    print(f"Part I: {count_all(b, False)}")
    print(f"Part II: {count_all(b, True)}")


if __name__ == "__main__":
    main()
