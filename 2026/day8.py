#!/usr/bin/env python3

import math
import sys


def char_at(seed: str, i: int) -> str:
    s = len(seed)
    while i > s:
        k = i - s
        n = (int(math.sqrt(8 * k + 1)) - 1) // 2
        if n * (n + 1) // 2 < k:
            n += 1
        prev = s + n * (n - 1) // 2
        i = prev + 2 * n - i
    return seed[i - 1]


def pswd(seed: str, s: int, l: int) -> str:
    return "".join(char_at(seed, i) for i in range(s, s + l))


def main():
    with open(sys.argv[1], "r") as f:
        input = f.read().splitlines()
    seed, s, l = list(input[0][6:]), int(input[1][16:]), int(input[2][17:])

    print(f"Part I: {pswd(seed, s, l)}")
    print(f"Part II: {pswd(seed, s + 100000000000000, l)}")

            
if __name__ == "__main__":
    main()
