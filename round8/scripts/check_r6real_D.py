#!/usr/bin/env python3
"""Real-word check for r6cover-D.md: for every w in R6 = (a(ab+)+)^6 with |w| <= MAXLEN,
   w primitive  <=>  (length vector l(w) not in V2 u V3)  or  some pattern N(S,+-2) holds.
Patterns exactly as in R4/reports/r6.md sec. 1 (startmis/endmis copied from r6/cover3lib.py).
Usage: python3 check_r6real_D.py [MAXLEN=27]   (MAXLEN 27: about 1 min)."""
import sys
from itertools import product

def startmis(S, X):
    r = [t for t in range(min(len(S), len(X))) if S[t] != X[t]]
    if len(X) < len(S): r.append(len(X))
    return r

def endmis(S, X):
    d = len(X) - len(S)
    r = [t for t in range(len(S)) if 0 <= t + d < len(X) and S[t] != X[t + d]]
    if len(X) < len(S): r.append(len(S) - len(X) - 1)
    return r

def per(v):
    return (v[0] == v[3] and v[1] == v[4] and v[2] == v[5]) or (v[0] == v[2] == v[4] and v[1] == v[3] == v[5])

def Npattern(z):
    for S in range(6):
        sq = z[(S + 3) % 6]
        A = startmis(z[S], sq); B = endmis(z[S], z[(S + 2) % 6])
        if A and B and min(A) <= max(B): return True
        C = startmis(z[S], z[(S - 2) % 6]); D = endmis(z[S], sq)
        if C and D and min(C) <= max(D): return True
    return False

def primitive(w):
    return (w + w).find(w, 1) == len(w)

def segments(maxlen):
    """all words of D = a(ab+)+ of length <= maxlen, by length"""
    out = {}
    def rec(cur):
        if len(cur) > maxlen: return
        if len(cur) >= 3: out.setdefault(len(cur), []).append(cur)
        for k in range(1, maxlen):
            nxt = cur + 'a' + 'b' * k
            if len(nxt) > maxlen: break
            rec(nxt)
    rec('a')
    return out

def main():
    MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 27
    seg = segments(MAX - 15)
    lens = sorted(seg)
    total = prim = cov = bad = 0
    def rec(z, used):
        nonlocal total, prim, cov, bad
        if len(z) == 6:
            w = ''.join(z); total += 1
            p = primitive(w)
            c = (not per([len(x) for x in z])) or Npattern(z)
            prim += p; cov += c
            if p != c:
                bad += 1
                if bad <= 5: print('MISMATCH', z, p, c)
            return
        rem = 6 - len(z) - 1
        for L in lens:
            if used + L + 3 * rem > MAX: break
            for s in seg[L]:
                rec(z + [s], used + L)
    rec([], 0)
    print(f'R6 words with |w| <= {MAX}: {total}; primitive {prim}; covered {cov}; mismatches {bad}')

main()
