#!/usr/bin/env python3
"""Minimum Spanning Tree Blitz: exact MST total weight, or -1.

Reads one undirected weighted graph and writes the total weight of its
minimum spanning tree, or -1 when the graph is not connected.  A graph
of one vertex is connected and its answer is 0.

Input: first line n m (vertex count, edge count); then m lines, each
"u v w" with 0-based endpoints and an integer weight 0 <= w < 2**62.
Edges may be loops (never used by a tree) or repeats of the same pair.

Algorithm: Kruskal's algorithm.  The input is parsed in one C-level
pass (map(int, data.split())); edge indices are ordered by weight
with the C sort (sorted(range(m), key=weights.__getitem__)); the
edges are then scanned once with an iterative union-find (path
halving, union by size), stopping as soon as n - 1 edges have been
taken.  All arithmetic is exact Python integers, so answers past
2**63 and weights up to 2**62 - 1 are handled exactly.

Modes: if /input/*.in exists, each file is solved to /output/<id>.out
(the grading mode); otherwise stdin is solved to stdout.
"""
import os
import sys


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    if n == 1:
        return 0
    m = nums[1]
    if m < n - 1:
        return -1
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    order = sorted(range(m), key=ws.__getitem__)
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for i in order:
        u = us[i]
        v = vs[i]
        pu = u
        while parent[pu] != pu:
            parent[pu] = parent[parent[pu]]
            pu = parent[pu]
        pv = v
        while parent[pv] != pv:
            parent[pv] = parent[parent[pv]]
            pv = parent[pv]
        if pu != pv:
            if size[pu] < size[pv]:
                pu, pv = pv, pu
            parent[pv] = pu
            size[pu] += size[pv]
            total += ws[i]
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    in_dir = "/input"
    names = []
    if os.path.isdir(in_dir):
        names = sorted(n for n in os.listdir(in_dir) if n.endswith(".in"))
    if names:
        os.makedirs("/output", exist_ok=True)
        for name in names:
            with open(os.path.join(in_dir, name), "rb") as fh:
                ans = solve(fh.read())
            with open(os.path.join("/output", name[:-3] + ".out"), "w") as fh:
                fh.write(str(ans))
                fh.write("\n")
    else:
        sys.stdout.write(str(solve(sys.stdin.buffer.read())))
        sys.stdout.write("\n")


if __name__ == "__main__":
    main()
