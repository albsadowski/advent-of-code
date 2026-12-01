#!/usr/bin/env python3

import sys

from collections import Counter
from functools import reduce


def product(ns: list[tuple[int, int]]) -> int:
    return reduce(lambda acc, n: acc * n[0], ns, 1)


def main():
    with open(sys.argv[1], "r") as f:
        ns = [int(l) for l in f.read().splitlines()]
    cnt = Counter(ns).most_common()
    mc, lc = cnt[:3], cnt[-3:]
    print(f"Part I: {product(mc)}")
    print(f"Part II: {product(lc)}")


if __name__ == "__main__":
    main()
