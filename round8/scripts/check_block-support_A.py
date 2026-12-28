#!/usr/bin/env python3
"""Minimal support of a nonzero f: Z_N -> Q whose push-forward to Z_{N/p} vanishes for every prime p in P
(a single coupling constraint that blocks all primes in P; skew-A.md section 9). Uncertainty-type claim tested:
minimal support = 2^|P|.  stdlib only; usage: python3 check_block-support_A.py N p1 p2 ... ; N=30 takes ~1 min."""
import sys, itertools
from fractions import Fraction

def nullity(rows, ncols):
    M = [r[:] for r in rows]; rank = 0
    for c in range(ncols):
        piv = next((r for r in range(rank, len(M)) if M[r][c] != 0), None)
        if piv is None: continue
        M[rank], M[piv] = M[piv], M[rank]
        pv = M[rank][c]
        for r in range(len(M)):
            if r != rank and M[r][c] != 0:
                f = Fraction(M[r][c], pv)
                M[r] = [a - f * b for a, b in zip(M[r], M[rank])]
        rank += 1
    return ncols - rank

def main():
    N = int(sys.argv[1]); P = [int(x) for x in sys.argv[2:]]
    for s in range(2, 2 ** len(P) + 1):
        for rest in itertools.combinations(range(1, N), s - 1):
            S = (0,) + rest
            rows = []
            for p in P:
                d = N // p
                for r in range(d):
                    row = [1 if i % d == r else 0 for i in S]
                    if any(row): rows.append(row)
            if nullity(rows, s) > 0:
                print(f"N={N} P={P}: minimal support {s}, e.g. {S}"); return
    print(f"N={N} P={P}: no support <= {2**len(P)} (unexpected)")

if __name__ == '__main__':
    main()
