#!/usr/bin/python3

import sys
import re
from typing import List, Tuple, Dict
from copy import deepcopy
from z3 import Real, Or, Solver, sat


def part1(f: List[str]) -> str:
    # ye ol recursive ezpz search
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
    # ultimately this is a really good problem for something like ocaml but i have python z3 instead
    TARGET = "X"
    # when we define points, one point is actually two variables since z3 cant do coords
    def v(n): return (Real(f"{n}.x"), Real(f"{n}.y"))
    s = Solver()
    for l in f:
        if m := re.fullmatch(r"(\w+) is at (\d+),(\d+)", l):
            x, y = v(m[1])
            s.add(x == int(m[2]), y == int(m[3]))
        elif m := re.fullmatch(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)", l):
            (x, y), (ox, oy) = v(m[1]), v(m[4])
            s.add(x == ox + int(m[2]), y == oy + int(m[3]))
        elif m := re.fullmatch(r"(\w+) is between (\w+) and (\w+)", l):
            (x, y), (ax, ay), (bx, by) = v(m[1]), v(m[2]), v(m[3])
            s.add(2 * x == ax + bx, 2 * y == ay + by)
        else:
            raise ValueError(f"invalid line '{l}'")

    assert s.check() == sat, "the lines contradict each other"
    tx, ty = v(TARGET)
    model = s.model()
    x, y = model.eval(tx, model_completion=True), model.eval(
        ty, model_completion=True)
    # ensure there is only one solution or sum ting wong
    s.add(Or(tx != x, ty != y))
    if s.check() == sat:
        print(
            f"warning: {TARGET} is not unique, {x},{y} is just one answer", file=sys.stderr)
    return f"{x},{y}"


if __name__ == "__main__":
    fname = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    f = [l.strip() for l in open(fname, "r").readlines() if l.strip()]

    print("Part 1:", part1(deepcopy(f)))
    print("Part 2:", part2(deepcopy(f)))
