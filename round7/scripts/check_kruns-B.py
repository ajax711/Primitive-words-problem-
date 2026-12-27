#!/usr/bin/env python3
"""Checks Theorem C of round7/reports/kruns-B.md (standard library, a few seconds).
accept(x) implements the certificate for gap vectors x read from a probe pair."""
import itertools, random
def primitive(x):
    n = len(x)
    return all(x[d:] + x[:d] != x for d in range(1, n) if n % d == 0)
def accept(x):
    n = len(x)
    if n % 4: return False
    P = [(x[2*i], x[2*i+1]) for i in range(n // 2)]
    g = []; i = 0
    while i < len(P):
        v = P[i][0]; i += 1; z = 0                     # probe pair: first entry tested, second free
        while i < len(P) and P[i][0] == P[i][1]: z += 1; i += 1
        if z == 0 or i == len(P): return False         # need >= 1 equal pair, then an unequal pair
        i += 1
        g += [v, 0, z]
    return primitive(tuple(g))
acc = per = 0
for n, k in ((12, 3), (16, 2), (20, 2)):               # soundness, all vectors
    for x in itertools.product(range(k), repeat=n):
        if accept(x):
            acc += 1; assert primitive(x), x
for n, k, ds in ((24, 2, (12, 8, 6)), (36, 2, (18, 12)), (24, 3, (8, 6)), (48, 2, (16, 12))):  # all proper powers with these roots
    for d in ds:
        for u in itertools.product(range(k), repeat=d):
            per += 1; assert not accept(u * (n // d)), u
print("soundness: %d accepted vectors all primitive; %d powers all rejected" % (acc, per))
rng = random.Random(1); cov = 0
while cov < 20000:
    K = rng.randint(2, 12)
    d = rng.choice([d for d in range(1, K + 1) if K % d == 0])
    v = [rng.randint(1, 3) for _ in range(d)] * (K // d); k = [2 * rng.randint(3, 5) for _ in range(d)] * (K // d)
    if rng.random() < .5: v[rng.randrange(K)] = rng.randint(1, 4)
    if rng.random() < .5: k[rng.randrange(K)] = 2 * rng.randint(3, 6)
    if sum(k) % 4 or any(v[i] == v[i-1] for i in range(K)): continue
    x = tuple(a for a, c in zip(v, k) for _ in range(c))
    x = x[1:] + x[:1]
    assert accept(x) == primitive(x), (v, k); cov += 1
print("coverage: %d random K-run vectors, accepted iff primitive" % cov)
