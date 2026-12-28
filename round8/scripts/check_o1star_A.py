#!/usr/bin/env python3
"""Agent A, round 8, wave 10: fold profile of O1* (block images of u(p,R) = 1_{pZ u RZ} with unbounded alpha != beta).
For every reflection c of Z_{pR} (token level) compute r(c) = number of mismatched chords and the number of
matched long-long chords. Claim: r(c) = 0 (c = 0), p-1 (c in pZ\\0), R-1 (c in RZ\\0), and p+R-3 otherwise (for p,R >= 3
coprime; the formula is |M| - |M n (M+c)| with M = pZ u RZ). Stdlib, < 10 s."""
from math import gcd
bad = tot = 0
for p in range(3, 30):
    for R in range(p + 1, 40):
        if gcd(p, R) != 1: continue
        n = p * R; M = set(i for i in range(n) if i % p == 0 or i % R == 0)
        for c in range(n):
            r = sum(1 for i in range(n) if (i in M) != (((c - i) % n) in M)) // 2
            if c == 0: exp = 0
            elif c % p == 0: exp = p - 1
            elif c % R == 0: exp = R - 1
            else: exp = p + R - 3
            tot += 1
            if r != exp: bad += 1; print('MISMATCH', p, R, c, r, exp)
print(f'O1* fold profile: {tot} (p,R,c) triples, {bad} deviations from r in {{0, p-1, R-1, p+R-3}}')
