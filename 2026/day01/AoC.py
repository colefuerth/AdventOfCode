#!/usr/bin/python3

import sys
from typing import List
from copy import deepcopy
from collections import defaultdict
from math import prod


def part1(f: List[int]) -> int:
    dd = defaultdict(int)
    for i in f:
        dd[i] += 1
    return prod(sorted(dd.keys(), key=lambda x: dd[x], reverse=True)[:3])


def part2(f: List[str]) -> int:
    dd = defaultdict(int)
    for i in f:
        dd[i] += 1
    return prod(sorted(dd.keys(), key=lambda x: dd[x])[:3])


if __name__ == "__main__":
    fname = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    f = [int(l.strip()) for l in open(fname, "r").readlines() if l.strip()]

    print("Part 1:", part1(deepcopy(f)))
    print("Part 2:", part2(deepcopy(f)))
