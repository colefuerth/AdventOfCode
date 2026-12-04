#!/usr/bin/python3

import sys
from typing import List
from copy import deepcopy
from itertools import pairwise


def matches(pattern: str, line: str) -> bool:
    # break into chunks
    chunks = [line[i: min(len(line), i + len(pattern))]
              for i in range(0, len(line), len(pattern))]
    # all have to be the same length
    chunks[-1] = chunks[-1].ljust(len(pattern), '?')
    # the pattern is a chunk too right?
    chunks.append(pattern)
    # now, transpose, strip "?", and check they are all the same
    for pos in zip(*chunks):
        stripped = [p for p in pos if p != "?"]
        if len(stripped) <= 1:
            continue
        if any(a != b for a, b in pairwise(stripped)):
            return False
    return True


def part1(f: List[str]) -> int:
    total = 0
    for line in f:
        line = line.strip("?")
        if len(line) <= 1:
            total += 1
            continue
        for l in range(1, len(line) + 1):
            if l == len(line) or matches(line[:l], line):
                total += l
                break
    return total


def part2(f: List[str]) -> int:
    return part1([''.join(f)])


if __name__ == "__main__":
    fname = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    f = [l.strip() for l in open(fname, "r").readlines() if l.strip()]

    print("Part 1:", part1(deepcopy(f)))
    print("Part 2:", part2(deepcopy(f)))
