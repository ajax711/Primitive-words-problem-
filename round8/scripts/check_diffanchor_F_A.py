#!/usr/bin/env python3
"""Round 8, agent A, wave 2: coverage of the shared-gap family F(n,p) for even n (computational only).
Standard library. Runtime: about 1 minute for nmax = 420.
Pattern classes: DA(r,beta,s) of check_diffanchor_A.py; single anchor with partners plus greedy direct chords;
generalised DA (difference equality D(s+n/q) = D(s+n/q+d) in place of two locals). Laminarity is checked by
cutting the cycle at a point inside no arc and requiring closed arcs pairwise disjoint or nested, no shared endpoint.
This is a coverage census, NOT a label-width claim: the greedy direct chords are not bounded in number.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_diffanchor_A import *
def laminar(arcs, n):
    # arcs: list of (start, length) closed arcs [start, start+len] mod n. need pairwise: disjoint closed, or nested
    # find cut point c (a gap between positions c-1|c) not strictly inside any arc
    cover = [0]*n
    for (a, L) in arcs:
        for t in range(1, L + 1): cover[(a + t) % n] += 1   # position a+t has a boundary c=a+t strictly inside arc
    cuts = [c for c in range(n) if cover[c] == 0]
    if not cuts: return False
    c = cuts[0]
    iv = sorted(((a - c) % n, (a - c) % n + L) for (a, L) in arcs)
    # closed intervals: pairwise disjoint or strictly nested with no shared endpoint
    used = set()
    for (l, r) in iv:
        if l in used or r in used: return False
        used.add(l); used.add(r)
    for i in range(len(iv)):
        for j in range(i + 1, len(iv)):
            (l1, r1), (l2, r2) = iv[i], iv[j]
            if l1 < l2 < r1 < r2: return False
    return True

def anchor_cover(x, betas):
    n = len(x); ps = primes(n)
    for beta in betas:
        for s in range(n):
            D0 = x[s] - x[(s + beta) % n]
            if D0 == 0: continue
            sg = (D0 > 0) - (D0 < 0)
            arcs = [(s, beta)]
            rest = []
            for q in ps:
                o = (s + n // q) % n
                Dq = x[o] - x[(o + beta) % n]
                if ((Dq > 0) - (Dq < 0)) != sg and laminar(arcs + [(o, beta)], n):
                    arcs.append((o, beta))
                else:
                    rest.append(q)
            # direct chords for the rest, greedy
            ok = True
            for q in rest:
                found = False
                for i in range(n):
                    if x[i] != x[(i + n // q) % n] and laminar(arcs + [(i, n // q)], n):
                        arcs.append((i, n // q)); found = True; break
                if not found: ok = False; break
            if ok: return (beta, s)
    return None

def gda_cover(x, betas):
    n = len(x); ps = primes(n)
    for r in ps:
        d = n // r
        for beta in betas:
            D = lambda t: x[t % n] - x[(t + beta) % n]
            for s in range(n):
                if D(s) == D(s + d): continue
                arcs = [(s, d + beta), ((s + beta) % n, d - beta)]
                ok = True
                for q in ps:
                    if q == r: continue
                    o = (s + n // q) % n; o2 = (o + d) % n
                    opts = []
                    if D(o) == 0 and D(o2) == 0: opts.append([(o, beta), (o2, beta)])
                    if D(o) == D(o2): opts.append([(o, d + beta), ((o + beta) % n, d - beta)])
                    # direct chords
                    for i in range(n):
                        if x[i] != x[(i + n // q) % n]: opts.append([(i, n // q)])
                    good = False
                    for op in opts:
                        if laminar(arcs + op, n): arcs += op; good = True; break
                    if not good: ok = False; break
                if ok: return (r, beta, s)
    return None


def run(nmin, nmax, special):
    orders = weak_orders(4); unc = []; tot = 0
    cases = [(n, p) for n in range(nmin, nmax + 1, 2) if len(primes(n)) >= 3 for p in primes(n)] + special
    for (n, p) in cases:
        ps = primes(n); pa = 1
        while n % (pa * p) == 0: pa *= p
        betas = sorted(set([1, 2, 3, 4, pa, 2 * pa]))
        for u in orders:
            x = [u[ftype(n, p, i) - 1] for i in range(n)]
            if not primitive(x): continue
            tot += 1
            if any(da_any(x, r, b) for r in ps for b in (1, 2, 3, 4) if b < n and da_flat(n, r, b)): continue
            if anchor_cover(x, betas) is not None: continue
            if gda_cover(x, betas) is None: unc.append((n, p, u))
    print("F(n,p), even n in [%d,%d] with omega>=3 and all p, plus" % (nmin, nmax), special, ":", tot,
          "primitive vectors;", len(unc), "not covered by the union of DA, anchor+direct-chord and generalised DA patterns")
    for w in unc[:10]: print("   uncovered:", w)
    return not unc

if __name__ == "__main__":
    import sys
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 420
    ok = run(30, nmax, [(270, 3), (750, 5), (294, 7), (726, 11), (810, 3)])
    print("OK (n = 30 is the only exception, see report)" if ok else "uncovered vectors listed above")
