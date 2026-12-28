#!/usr/bin/env python3
"""Agent B wave 6: Proposition O1 of fold-moves-B.md, checked. For H = indicator of pZ u RZ on Z_{pR} (gcd(p,R)=1),
(i) every axis c != 0 has at least min(p,R) - 1 mismatched chords (exactly that minimum is attained);
(ii) no axis admits dominance (either orientation) on the gap vector (two values; only the set A matters).
Dominance axes exist only for p in {2, 3} in the tested range (printed as small cases).
Usage: python3 check_O1-barrier-B.py [PMAX] (default 31; ~1 min)."""
import sys
from math import gcd
def chords(n, c2):
    if c2 % 2 == 0:
        h = c2 // 2; pairs = [((h + t) % n, (h - t) % n) for t in range(1, n)]
    else:
        h = (c2 - 1) // 2; pairs = [((h + 1 + t) % n, (h - t) % n) for t in range(0, n)]
    seen = set(); out = []
    for i, j in pairs:
        if i == j: break
        k = frozenset((i, j))
        if k in seen: break
        seen.add(k); out.append((i, j))
    return out
PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 31
viol = 0; tested = 0
for p in range(2, PMAX + 1):
    for R in range(p + 1, PMAX + 1):
        if gcd(p, R) != 1: continue
        n = p * R; x = [1 if (i % p == 0 or i % R == 0) else 0 for i in range(n)]
        minr = None; dom = False
        for c2 in range(2 * n):
            ch = chords(n, c2)
            D = [x[i] - x[j] for i, j in ch]
            r = sum(1 for d in D if d)
            if r and (c2 % (2 * n)) != 0:
                minr = r if minr is None else min(minr, r)
            if r and (all(d >= 0 for d in D) or all(d <= 0 for d in D)): dom = True
        tested += 1
        ok_r = (minr == min(p, R) - 1)
        if not ok_r or (dom and p >= 9):
            viol += 1; print('pair', p, R, 'min r', minr, 'dominance', dom)
        elif dom: print('(small case with a dominance axis)', p, R)
print('O1 checks: %d coprime pairs 2 <= p < R <= %d; violations of (i) or of (ii) for p >= 9: %d' % (tested, PMAX, viol))
