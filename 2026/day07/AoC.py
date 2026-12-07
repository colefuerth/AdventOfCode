#!/usr/bin/python3

import sys
import re
from typing import List, Tuple, Optional, Dict
from copy import deepcopy


def part1(f: List[str]) -> str:
    def explore(item: str, world: Dict[str, str]) -> Tuple[int, int]:
        s = world[item]
        if re.fullmatch(r"\w+ is at \d+,\d+", s):
            x, y = map(int, s.split(" ")[-1].split(","))
            return (x, y)
        elif re.fullmatch(r"\w+ is [+-]\d+,[+-]\d+ from \w+", s):
            dx, dy = map(int, s.split(" ")[2].split(","))
            x, y = explore(s.split(" ")[-1], world)
            return (x + dx, y + dy)
        elif re.fullmatch(r"\w+ is between \w+ and \w+", s):
            a = s.split(" ")[3]
            b = s.split(" ")[5]
            x1, y1 = explore(a, world)
            x2, y2 = explore(b, world)
            return ((x1 + x2) // 2, (y1 + y2) // 2)
        else:
            print(f"invalid line '{s}'")
            exit(1)
    x, y = explore("SHOVEL", {l.split(" ")[0]: l for l in f})
    return f"{x},{y}"


def part2(f: List[str]) -> str:
    x, y = explore("X", {l.split(" ")[0]: l for l in f})
    return f"{x},{y}"


if __name__ == "__main__":
    fname = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    f = [l.strip() for l in open(fname, "r").readlines() if l.strip()]

    print("Part 1:", part1(deepcopy(f)))
    print("Part 2:", part2(deepcopy(f)))
