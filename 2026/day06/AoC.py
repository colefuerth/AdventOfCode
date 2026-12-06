#!/usr/bin/python3

import sys
from typing import List, Dict, Set, Optional, Tuple
from copy import deepcopy
from collections import defaultdict
from itertools import pairwise


def distance_from_node(node: int, graph: Dict[int, Set[int]]) -> Dict[int, int]:
    weights: Dict[int, int] = {node: 0}
    distance = 0
    while len(weights) < len(graph):
        distance += 1
        staging: Dict[int, int] = {}
        for n in weights:
            for adj in graph[n]:
                if adj not in weights and adj not in staging:
                    staging[adj] = distance
        weights.update(staging)
    return weights


def part1(graph: Dict[int, Set[int]]) -> int:
    # the four corner nodes will be the ones with only two edges
    # the middle node will be the one with the smallest squared distance from the four edges
    edges = [n for n, e in graph.items() if len(e) == 2]
    total_weights = defaultdict(int)
    for e in edges:
        for n, w in distance_from_node(e, graph).items():
            total_weights[n] += w ** 2
    return min(total_weights, key=lambda x: total_weights[x])


def interpolate_along_diagonal(p1, p2):
    x1, y1 = p1
    x2, y2 = p2
    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1
    x = range(x1, x2 + sx, sx)
    y = range(y1, y2 + sy, sy)
    return list(zip(x, y))


def part2(graph: Dict[int, Set[int]]) -> List[Tuple[int, int]]:
    known_points, target_point = (
        {1: (47, 30), 2: (29, 59), 3: (56, 35)}, 2026
    ) if len(graph) > 9 else (
        {1: (11, 20), 2: (10, 22), 3: (12, 20)}, 7
    )
    
    # start by finding the distances between the target point to each of the known points
    dfn = distance_from_node(target_point, graph)
    
    # now, for each of those known points, generate a set of all the cartesian points that are distance d from that point
    diamonds: Dict[int, Set[Tuple[int, int]]] = defaultdict(set)
    for boi in range(1, 4):
        p = known_points[boi]
        d = dfn[boi]
        cardinal_points = {
            'N': (p[0], p[1] + d),
            'E': (p[0] + d, p[1]),
            'S': (p[0], p[1] - d),
            'W': (p[0] - d, p[1]),
        }
        for a, b in pairwise("NESWN"):
            diamonds[boi].update(interpolate_along_diagonal(cardinal_points[a], cardinal_points[b]))
    # the target point should be in all three
    return list(diamonds[1] & diamonds[2] & diamonds[3])


if __name__ == "__main__":
    fname = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    f = [l.strip() for l in open(fname, "r").readlines() if l.strip()]

    graph: Dict[int, Set[int]] = defaultdict(set)
    for edges in f:
        base, nodes = edges.split("-")
        base = int(base)
        nodes = [int(node) for node in nodes.split(",")]
        graph[base].update(nodes)
        for node in nodes:
            graph[node].add(base)
            
    # print(interpolate_along_diagonal((0, -1), (3, -4)))

    print("Part 1:", part1(deepcopy(graph)))
    print("Part 2:", part2(deepcopy(graph)))
    print("part 2 is one of the options above")
