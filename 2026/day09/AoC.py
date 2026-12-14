#!/usr/bin/python3

import sys
from typing import List, Tuple
from copy import deepcopy
from itertools import product

# from a current spot, what in that direction is acceptable to route to
acceptable_adj = {
    (-1, 0): "|F7.",
    (1, 0): "|LJ.",
    (0, -1): "-FL.",
    (0, 1): "-J7."
}

# if we invert the directions we can reuse acceptable_adj
# to check what should be in the current spot based on what
# is available next to it
adj_to_cur = {
    tuple(map(lambda x: -x, a)): b for a, b in acceptable_adj.items()
}

trace_times = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

# return the list of available spots (relative)
def available_adj(pos: Tuple[int, int], board: List[List[str]]) -> List[Tuple[int, int]]:
    ret: List[Tuple[int, int]] = []
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        x, y = pos[0] + dx, pos[1] + dy
        if 0 <= x < len(board) and 0 <= y < len(board[0]) and board[x][y] in acceptable_adj[(dx, dy)]:
            ret.append((dx, dy))
    return ret


def part1(f: List[List[str]]) -> int:
    # break each pass into two:
    # 1. the deduction pass: for each position, check if it has two "must" connections around it based on its surroundings. mark those
    # 2. for each of the musts set in this pass, if there are two musts on a blank '.' then we know what it is
    print('\n'.join(''.join(line) for line in f))
    print()
    last_pass = ""
    while (lp := ''.join(''.join(line) for line in f)) != last_pass:
        last_pass = lp
        for x, row in enumerate(f):
            for y in range(len(row)):
                if f[x][y] == ".":
                    aa = available_adj((x, y), f)
                    for adj in [aa, [a for a in aa if f[x + a[0]][y + a[1]] not in "."]]:
                        if len(adj) == 2:
                            # if only two spots are available, we can deduce this spot
                            # whichever non-"." item is valid for both adj positions we want to route to,
                            # is what is supposed to be in the current position
                            a, b = adj
                            trace = ''.join(
                                set(adj_to_cur[a]).intersection(adj_to_cur[b]))
                            trace = trace.replace(".", "")
                            assert len(trace) == 1
                            f[x][y] = trace
                            break
        print('\n'.join(''.join(line) for line in f))
        print()
    print_time = 0
    for x, y in product(range(len(f)), range(len(f[0]))):
        if f[x][y] not in ".#":
            print(f"position {x},{y}:{f[x][y]} takes {trace_times[f[x][y]] * (1 + x + (1000 * y))}")
            print_time += trace_times[f[x][y]] * (1 + x + (1000 * y))
    return print_time


def part2(f: List[str]) -> int:
    return 0


if __name__ == "__main__":
    fname = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    f = [list(l.strip()) for l in open(fname, "r").readlines() if l.strip()]

    print("Part 1:", part1(deepcopy(f)))
    print("Part 2:", part2(deepcopy(f)))

# note for tomorrow: we are missing a case in the top left of the example where there are three possible points but the two known adjacents are pointing inwards and must both connect to us
