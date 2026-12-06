#!/usr/bin/env python3

import re
import sys

from collections import defaultdict, deque
from itertools import product


def load() -> dict[int, set[int]]:
    g = defaultdict(set)
    with open(sys.argv[1], "r") as f:
        for l in [
            [int(n) for n in re.split(r"[,-]", l)]
            for l in f.read().splitlines()
        ]:
            g[l[0]].update(l[1:])
            for n in l[1:]:
                g[n].add(l[0])
    return g


def part_1(g: dict[int, set[int]]) -> int:
    while len(g) > 1:
        for bn in [k for k, v in g.items() if len(v) in (2, 3)]:
            for n in g[bn]:
                g[n].remove(bn)
            del g[bn]

    return next(iter(g.keys()))


def bfs(g: dict[int, set[int]], start: int):
    dist, q = {start: 0}, deque([start])
    while q:
        n = q.popleft()
        for b in g[n]:
            if b not in dist:
                dist[b] = dist[n] + 1
                q.append(b)
    return dist


def part_2(g: dict[set[int]]) -> str:
    pts, target = [(1, 47, 30), (2, 29, 59), (3, 56, 35)], 2026
    corners = [k for k, v in g.items() if len(v) == 2]
    a = corners[0]
    da = bfs(g, a)

    opp = max(corners, key=lambda n: da[n])
    b = next(n for n in corners if n not in (a, opp))
    db, w = bfs(g, b), da[b]

    for swap, sx, sy in product((False, True), (-1, 1), (-1, 1)):
        def orient(n: int):
            x = (da[n] - db[n] + w) // 2
            y = (da[n] + db[n] - w) // 2
            if swap:
                x, y = y, x
            return sx * x, sy * y

        n, x, y = pts[0]
        rx, ry = orient(n)
        tx, ty = x - rx, y - ry

        def absolute(n: int):
            x, y = orient(n)
            return x + tx, y + ty

        if all(absolute(n) == (x, y) for n, x, y in pts):
            return absolute(target)

    raise ValueError("not found!")


def main():
    print(f"Part I: {part_1(load())}")
    print(f"Part II: {part_2(load())}")

            
if __name__ == "__main__":
    main()
