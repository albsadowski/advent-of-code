#!/usr/bin/env python3

import sys


def check_prefix(s: str, l: int) -> bool:
    p = list(s[:l])
    for i in range(l, len(s), l):
        for j in range(l):
            if i + j >= len(s):
                break
            if s[i + j] == "?":
                continue
            if p[j] == "?" and s[i + j] != "?":
                p[j] = s[i + j]
            if p[j] != s[i + j]:
                return False
    return True


def shortest_prefix(s: str) -> int:
    for i in range(1, len(s)):
        if check_prefix(s, i):
            return i
    return len(s)


def main():
    with open(sys.argv[1], "r") as f:
        ls = f.read().splitlines()

    print(f"Part I: {sum(shortest_prefix(l) for l in ls)}")
    print(f"Part II: {shortest_prefix(''.join(ls))}")


if __name__ == "__main__":
    main()
