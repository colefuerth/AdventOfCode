#!/usr/bin/python3

import sys
from typing import List
from copy import deepcopy


def part1(program: str) -> int:
    pos = 0
    repeating = "roygbv"
    for step in program:
        next_pos = repeating.index(step)
        rel_pos = pos % len(repeating)
        pos += next_pos - rel_pos + \
            (len(repeating) if next_pos <= rel_pos else 0)
    return pos


def part2(f: str) -> int:
    return part1("".join([c * f.count(c) for c in "rvbgyo"]))


if __name__ == "__main__":
    fname = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    program = [l.strip() for l in open(fname, "r").readlines() if l.strip()][0]

    print("Part 1:", part1(deepcopy(program)))
    print("Part 2:", part2(deepcopy(program)))
