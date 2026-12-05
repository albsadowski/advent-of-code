#!/usr/bin/env python3

import sys


def as_int(s: str) -> int | None:
    try:
        return int(s)
    except:
        return None


def process(disp: int, b: str) -> int:
    if (num := as_int(b)) is not None:
        return disp * 10 + num
    elif b.startswith("*"):
        return disp * int(b[1:])
    elif b.startswith("/"):
        return disp // int(b[1:])
    elif "->" in b:
        f, t = b.split("->")
        return int("".join(t if c == f else c for c in str(disp)))
    elif b == "oct":
        return int(str(oct(disp))[2:])
    elif b == "bksp":
        return 0 if disp < 10 else disp // 10
    raise ValueError(f"what's {b}?")


def part_1(bs: list[str]) -> int:
    nums, q = set(), [(0, b, 0) for b in bs]
    while q:
        disp, button, depth = q.pop()
        n = process(disp, button)
        nums.add(n)
        if depth < 2:
            q.extend((n, b, depth + 1) for b in bs)
    return sum(nums)


def part_2(bs: list[str]) -> int:
    nums, q = set(), [(0, b) for b in bs]
    while q:
        disp, button = q.pop()
        n = process(disp, button)
        if n not in nums and n < 10000:
            nums.add(n)
            q.extend((n, b) for b in bs)
    return sum(nums)


def main():
    with open(sys.argv[1], "r") as f:
        bs = f.read().strip()[1:-1].split("] [")

    print(f"Part I: {part_1(bs)}")
    print(f"Part II: {part_2(bs)}")

            
if __name__ == "__main__":
    main()
