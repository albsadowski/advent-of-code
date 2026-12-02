#!/usr/bin/env python3

import sys

from collections import Counter


SEQ = "roygbv"


def is_empty(cnt: Counter) -> bool:
    for r in cnt.values():
        if r > 0:
            return False
    return True


def goto(start: int, c: str) -> int:
    curr = start + 1
    while SEQ[curr % len(SEQ)] != c:
        curr += 1
    return curr


def part_1(input: str) -> int:
    dist = 0
    for c in input:
        dist = goto(dist, c)
    return dist


def part_2(input: str) -> int:
    dist, cnt = 0, Counter(input)
    while not is_empty(cnt):
        mc, md = None, dist
        for (c, r) in cnt.items():
            if r == 0:
                continue
            if (d := goto(dist, c)) > md:
                mc = c
                md = d
        cnt[mc] -= 1
        dist = md
    return dist


def main():
    with open(sys.argv[1], "r") as f:
        input = f.read().strip()
    print(f"Part I: {part_1(input)}")
    print(f"Part II: {part_2(input)}")


if __name__ == "__main__":
    main()
