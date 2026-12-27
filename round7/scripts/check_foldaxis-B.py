#!/usr/bin/env python3
"""Checks for round7/reports/foldaxis-B.md. Standard library, about 1 minute.
Theorem A: #good axes >= n*prod(1-p^-v), exhaustively. Conjecture R: binary/ternary run-word version; 4-letter failure."""
import itertools
def primitive(x):
    n = len(x)
    return all(x[d:] + x[:d] != x for d in range(1, n) if n % d == 0)
sg = lambda v: (v > 0) - (v < 0)
def bound(n):
    r, m, p = n, n, 2
    while m > 1:
        q = 1
        while m % p == 0: m //= p; q *= p
        if q > 1: r = r // q * (q - 1)
        p += 1
    return r
def runs(D):
    return tuple(D[i] for i in range(len(D)) if D[i] != D[i-1])
def lyndon(n, k):
    w = [-1]
    while w:
        w[-1] += 1
        m = len(w)
        if m == n: yield tuple(w)
        while len(w) < n: w.append(w[len(w) - m])
        while w and w[-1] == k - 1: w.pop()
for k, N in ((2, 15), (3, 10), (4, 8)):
    cnt = tight = missR = 0; ex = None
    for n in range(2, N + 1):
        for x in lyndon(n, k):
            good = 0; r_ok = False
            for c in range(n):
                D = tuple(x[i] - x[(c - i) % n] for i in range(n))
                good += primitive(D)
                R = runs(tuple(map(sg, D)))
                r_ok |= bool(R) and primitive(R)
            assert good >= bound(n), (x, good)
            cnt += 1; tight += good == bound(n)
            if not r_ok: missR += 1; ex = ex or x
    print("k=%d n<=%d: %d primitive necklaces, Theorem A ok (bound attained %d times); run-word misses %d %s"
          % (k, N, cnt, tight, missR, ex or ""))
