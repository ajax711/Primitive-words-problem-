#!/usr/bin/env python3
"""Agent B2, blockcert2-B2.md §9: two-level run design vs. concatenations of S3 fold languages.
E_i = {u : |u| odd, prod_{t<|u|/2} g_i(u_t, u_{|u|-1-t}) in T_i} (centre letter ignored), L = E_1 . E_2.
Design: fine blocks X0 = 0^24, X1 = 0^3 1^6 0^15; super-blocks Y0 = X1^D, Y1 = X1^A X0^f X1^(D-A-f) (f = 6).
For each m, compute membership of phi(zeta) for all zeta in {Y0,Y1}^m and report whether it is constant.
Control: two random binary blocks of the same length.
Variant 2 (common zero-run): Y0 = X0^f X1^(D-f), Y1 = X0^f X1^A X0^f X1^(D-2f-A).
Usage: python3 check_twolevel-B2.py TRIALS MMAX D A SEED [VARIANT]     e.g. 20 4 8 1 1 2
"""
import sys, random, itertools
from itertools import permutations
P = list(permutations(range(3)))
MUL = {(p, q): tuple(p[q[i]] for i in range(3)) for p in P for q in P}
ID = (0, 1, 2)
def member(w, g1, T1, g2, T2):
    n = len(w); b = [int(ch) for ch in w]
    # prefix values: pre[c] for odd c; computed per c in O(c)
    def fold(u0, c, g):
        f = ID
        for t in range(c // 2):
            f = MUL[(f, g[(b[u0 + t], b[u0 + c - 1 - t])])]
        return f
    for c in range(1, n, 2):
        if (n - c) % 2 == 1 and fold(0, c, g1) in T1 and fold(c, n - c, g2) in T2:
            return True
    return False
def main():
    trials, mmax, D, A, seed = map(int, sys.argv[1:6]); rng = random.Random(seed)
    variant = int(sys.argv[6]) if len(sys.argv) > 6 else 1
    X0 = '0' * 24; X1 = '0' * 3 + '1' * 6 + '0' * 15; f = 6
    if variant == 1:
        Y0 = X1 * D; Y1 = X1 * A + X0 * f + X1 * (D - A - f)
    else:
        Y0 = X0 * f + X1 * (D - f); Y1 = X0 * f + X1 * A + X0 * f + X1 * (D - 2 * f - A)
    L = len(Y0)
    res = {'design': [0, 0], 'control': [0, 0]}
    for _ in range(trials):
        g1 = {(x, y): rng.choice(P) for x in (0, 1) for y in (0, 1)}
        g2 = {(x, y): rng.choice(P) for x in (0, 1) for y in (0, 1)}
        T1 = set(rng.sample(P, 1)); T2 = set(rng.sample(P, 1))
        C0 = ''.join(rng.choice('01') for _ in range(L)); C1 = ''.join(rng.choice('01') for _ in range(L))
        for name, (Z0, Z1) in (('design', (Y0, Y1)), ('control', (C0, C1))):
            for m in range(2, mmax + 1):
                vals = {member(''.join(Z0 if s == 0 else Z1 for s in z), g1, T1, g2, T2)
                        for z in itertools.product((0, 1), repeat=m)}
                res[name][0] += 1
                res[name][1] += (len(vals) == 1)
    for k, (tot, const) in res.items():
        print(f"{k}: {const}/{tot} (automaton, m) cases constant over all fillings")
main()
