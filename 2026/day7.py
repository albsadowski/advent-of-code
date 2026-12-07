#!/usr/bin/env python3

import re
import sys

from sympy import symbols, solve


def point(name: str):
    return symbols(f"{name.lower()}_x {name.lower()}_y")


def solve_positions(lines: list[str]):
    eqs = []
    for l in lines:
        match l:
            case _ if m := re.fullmatch(r"(\w+) is at ([+-]?\d+),([+-]?\d+)", l):
                a, x, y = m.groups()
                ax, ay = point(a)
                eqs.extend([ax - int(x), ay - int(y)])
            case _ if m := re.fullmatch(r"(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)", l):
                a, x, y, b = m.groups()
                ax, ay = point(a)
                bx, by = point(b)
                eqs.extend([ax - bx - int(x), ay - by - int(y)])
            case _ if m := re.fullmatch(r"(\w+) is between (\w+) and (\w+)", l):
                c, a, b = m.groups()
                cx, cy = point(c)
                ax, ay = point(a)
                bx, by = point(b)
                eqs.extend([2 * cx - ax - bx, 2 * cy - ay - by])
    return solve(eqs)


def main():
    with open(sys.argv[1], "r") as f:
        input = f.read().splitlines()

    s = solve_positions(input)
    print(f"Part I: {s[symbols('shovel_x')]},{s[symbols('shovel_y')]}")
    print(f"Part II: {s[symbols('x_x')]},{s[symbols('x_y')]}")

            
if __name__ == "__main__":
    main()
