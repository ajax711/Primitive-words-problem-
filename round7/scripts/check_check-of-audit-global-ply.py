#!/usr/bin/env python3
"""Checks for round7/reports/check-of-audit-global-ply.md (standard library, about 1 s).
 1  the parity example: a mirrored chain set off the diagonal on which psi(x-y) = 0 occurs
 2  Lemma: for delta supported on a window of W+1 indices with psi(delta) = 0, (K!)^W * delta is an INTEGER combination of chain edges
"""
import itertools, random
from fractions import Fraction as Fr
from math import factorial
random.seed(11)
# 1: M = 2, edges 2e_1+2e_2 on x and on y, twin e_x1+e_y1, v* = e_x1, offset (2,2;1,1); psi(u) = u_1 - u_2
seen0 = 0
for k, t, a, b in itertools.product(range(12), repeat=4):
    x = (2+k+t+2*a, 2+2*a); y = (1+t+2*b, 1+2*b)
    assert x != y                                   # the set avoids the diagonal
    seen0 += (x[0]-y[0]) - (x[1]-y[1]) == 0
assert seen0 == 12**3                               # psi(x-y) = 0 whenever the multiplicity of v* is 0
print("1 parity example: diagonal avoided, psi = 0 at", seen0, "points")
# 2
n = frac = 0
for _ in range(20000):
    K = random.choice((2, 3, 4)); W = random.randint(1, 5); M = W+1+random.randint(0, 4); j = random.randint(0, M-W-1)
    e = [(random.randint(1, K), random.randint(1, K)) for _ in range(M-1)]
    nu = [Fr(1)]
    for a, b in e: nu.append(-nu[-1]*Fr(a, b))
    d = [0]*M                                       # random integer kernel vector supported on [j, j+W]
    for i in range(j, j+W): d[i] = random.randint(-4, 4)
    last = -sum(nu[i]*d[i] for i in range(j, j+W))/nu[j+W]
    q = last.denominator
    d = [q*v for v in d]; d[j+W] = int(last*q)
    assert sum(a*b for a, b in zip(nu, d)) == 0
    lam, prev = [], Fr(0)
    for l in range(M-1):
        lam.append(Fr(d[l] - (e[l-1][1]*prev if l else 0))/e[l][0]); prev = lam[-1]
    assert d[M-1] == e[-1][1]*lam[-1]
    assert all(v == 0 for l, v in enumerate(lam) if not j <= l < j+W)
    assert all((factorial(K)**W*v).denominator == 1 for v in lam)
    frac += any(v.denominator > 1 for v in lam); n += 1
print(f"2 {n} kernel vectors, {frac} with non-integral edge coordinates before scaling")
print("ALL CHECKS PASSED")
