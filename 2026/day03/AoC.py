#!/usr/bin/python3

import sys
from typing import List
from copy import deepcopy
from itertools import combinations


def part1(forest: List[List[int]]) -> int:
    squares = 0
    for y, row in enumerate(forest[:-1]):
        if len(row) <= 1:
            continue
        for a, b in combinations(row, r=2):
            if y + b - a < len(forest) and all(tree in forest[y + b - a] for tree in [a, b]):
                squares += 1
    return squares


def part2(forest: List[List[int]]) -> int:
    points = {(x, y) for y, row in enumerate(forest) for x in row}
    squares = 0
    # pick two points, check if they are diagonals in a square
    for (x1, y1), (x2, y2) in combinations(points, 2):
        sx, sy, dx, dy = x1 + x2, y1 + y2, x2 - x1, y2 - y1
        if (sx + sy) % 2:
            # if one is even and one is odd, it wont work out
            continue
        # find the center point, rotate both points 90 degrees about it
        if ((sx - dy) // 2, (sy + dx) // 2) in points and ((sx + dy) // 2, (sy - dx) // 2) in points:
            # if both exist, bobs your uncle
            squares += 1
    return squares // 2  # each square has two diagonals. easier than keeping track as we go


if __name__ == "__main__":
    fname = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    f = [l.strip() for l in open(fname, "r").readlines() if l.strip()]
    forest = [[i for i, x in enumerate(y) if x == "#"] for y in f]

    print("Part 1:", part1(deepcopy(forest)))
    print("Part 2:", part2(deepcopy(forest)))
