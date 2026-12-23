"""Finite checks for sector-splice.md. Only uses the standard library."""
from itertools import combinations
from math import gcd


def forests(n, edges, components):
    if len(edges) < n - 1:
        return
    if n == 1:
        yield []
        return
    for i, (a, b) in enumerate(edges):
        u, v = components[a], components[b]
        if u == v:
            continue
        compatible = [(c, d) for c, d in edges[i+1:]
                      if not (a < c < b < d or c < a < d < b)]
        for rest in forests(n-1, compatible, [v if j == u else j for j in components]):
            yield [(a, b)] + rest


def check_sector(n, tree, root):
    end = (root+1) % n
    # Bit j = marker interval between successive selected boundaries j and j+1.
    masks = {root: 0}
    for _ in range(n):
        for a,b in tree:
            interval = (1 << b) - (1 << a)
            if a in masks:
                masks[b] = masks[a] ^ interval
            if b in masks:
                masks[a] = masks[b] ^ interval
    result = masks[end]
    if root == n-1:
        result ^= (1 << n) - 1
    assert result == 1 << root


def index_example(r):
    # First half has a peak at 0, second half at n.
    n = r+1
    f = [(-2)**i for i in range(n)]
    f += [-x for x in f]
    p = r if f[r] > 0 else n+r
    assert f[p] == 2**r and gcd(f[0], f[p]) == 1
    residue = [int(i == p) for i in range(2*n)]
    for base in (0,n):
        for i in range(base+r, base, -1):
            assert f[i] + 2*f[i-1] == 0
            residue[i-1] -= 2*residue[i]
            residue[i] = 0
    assert residue[0] - residue[n] == 2**r


if __name__ == '__main__':
    count = tests = 0
    for n in (2,4,6,8):
        for tree in forests(n, list(combinations(range(n),2)), list(range(n))):
            count += 1
            for i in range(n):
                check_sector(n, tree, i)
                tests += 1
    assert count == 8038
    for r in range(1,65):
        index_example(r)
    print(count, "trees,", tests, "sector selections, 64 index examples")
