#!/usr/bin/python3

import sys
from typing import List, Tuple
from copy import deepcopy
import re
from itertools import product, chain
from functools import cache


def cycle(a: int, ins: str) -> int:
    acc = a
    if re.fullmatch(r"\d", ins):
        acc = acc * 10 + int(ins)
    elif re.fullmatch(r"\*\d", ins):
        acc *= int(ins[1:])
    elif re.fullmatch(r"/\d", ins):
        acc //= int(ins[1:])
    elif re.fullmatch(r"\d->\d", ins):
        acc = int(str(acc).replace(ins[0], ins[-1]))
    elif ins == "oct":
        acc = int(oct(acc)[2:])
    elif ins == "bksp":
        acc //= 10
    else:
        print("sum ting wong {ins}")
        exit(1)
    return acc if acc < 10000 else a


def part1(program: List[str]) -> int:
    def run(program: List[str]) -> int:
        acc: int = 0
        for ins in program:
            acc = cycle(acc, ins)
        return acc
    return sum({run(p) for p in chain.from_iterable(product(program, repeat=r) for r in range(1, 4))})


def part2(f: List[str]) -> int:
    a = {0}
    last_len = 0
    while last_len != len(a):
        last_len = len(a)
        for acc, ins in product(a.copy(), f):
            a.add(cycle(acc, ins))
    return sum(a)


if __name__ == "__main__":
    fname = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    f = [l.strip() for l in open(fname, "r").readlines() if l.strip()]
    f = f[0].replace("[", "").replace("]", "").split(" ")

    print("Part 1:", part1(deepcopy(f)))
    print("Part 2:", part2(deepcopy(f)))
