#!/usr/bin/python3

import sys
from typing import List, Tuple
from copy import deepcopy
from bisect import bisect_right


def part1(f: List[str]) -> int:
    seed, password_start, password_length = [l.split(" ")[-1] for l in f]
    seed, password_start, password_length = list(
        seed), int(password_start), int(password_length)
    N = 1
    while len(seed) < password_start + password_length:
        seed += reversed(seed[N - 1:N*2 - 1])
        N += 1
    return ''.join(seed[password_start - 1:password_start + password_length - 1])


def part2(f: List[str]) -> int:
    seed, password_start, password_length = [l.split(" ")[-1] for l in f]
    seed, password_start, password_length = list(
        seed), int(password_start), int(password_length)
    N = 1
    password_start += 100000000000000
    # define each region as a [start, end] -> [start, end] (inclusive) up to the desired size, first
    # then, we can walk these regions backwards one character at a time to find the source character
    regions = [(1, len(seed))]
    while regions[-1][1] < password_start + password_length:
        end = regions[-1]
        regions.append((end[1] + 1, end[1] + N))
        N += 1

    # binary search the ranges
    def find_range(ranges, target):
        idx = bisect_right(ranges, target, key=lambda r: r[0]) - 1
        if idx >= 0:
            start, end = ranges[idx]
            if start <= target <= end:
                return idx
        print("sum ting wong")
        exit(1)

    # now, we need to be able to walk these regions backwards
    def walk(pos: int, regions: List[Tuple[int, int]]) -> str:
        if pos <= len(seed):
            return seed[pos - 1]
        N = find_range(regions, pos)
        _, end = regions[N]
        # the distance pos from the start of the region is how far from the end of the source group it must come from
        # remember that pos is a [1, ...) interval, and so is everything except the original range
        return walk(
            N + end - pos,
            regions
        )
    return ''.join(walk(pos, regions) for pos in range(password_start, password_start + password_length))


if __name__ == "__main__":
    fname = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    f = [l.strip() for l in open(fname, "r").readlines() if l.strip()]

    print("Part 1:", part1(deepcopy(f)))
    print("Part 2:", part2(deepcopy(f)))
