#!/usr/bin/env python3
"""Checks for round7/reports/scout-B.md. Standard library, about 1 minute.
1. log-index lemma: computed optimal index of random CNF-shaped trees <= 1+floor(log2 n).
2. decoding lift: exhaustive soundness on gap vectors of length 4, 8 (and 12 over {0,1})."""
import itertools, random
def primitive(x):
    n = len(x)
    return all(x[d:] + x[:d] != x for d in range(1, n) if n % d == 0)
sg = lambda v: (v > 0) - (v < 0)

def tree(n, rng):            # random binary tree shape with n leaves; returns (leaves, index bound of the strategy)
    if n == 1: return 1
    k = rng.randint(1, n - 1)
    a, b = tree(k, rng), tree(n - k, rng)
    small, big = (a, b) if k <= n - k else (b, a)
    return max(1 + small, big)
rng = random.Random(1)
for _ in range(20000):
    n = rng.randint(1, 200)
    assert tree(n, rng) <= n.bit_length()   # = 1+floor(log2 n)
print("log-index: 20000 random trees ok")

tot = 0
for n, k in ((4, 6), (8, 4), (12, 2)):
    for x in itertools.product(range(k), repeat=n):
        s = tuple(sg(x[2*i] - x[2*i+1]) for i in range(n // 2))
        if primitive(s):
            tot += 1
            assert primitive(x), x
print("decoding lift: %d vectors with primitive signature, all primitive" % tot)
bad = (0, 1, 1, 0, 1, 1)[:6]     # n = 6 is not divisible by 4; the restriction 4 | n is needed
s = tuple(sg(bad[2*i] - bad[2*i+1]) for i in range(3))
print("4|n needed: x =", bad, "signature", s, "sig primitive", primitive(s), "x primitive", primitive(bad))
