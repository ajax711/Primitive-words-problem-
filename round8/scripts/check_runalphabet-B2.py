#!/usr/bin/env python3
"""Agent B2, blockcert2-B2.md §9, Lemma Z check (zero-background run alphabet for group-valued folds).
G = S3 (exponent 6). g : {0,1}^2 -> G random. Blocks X0 = 0^d, X1 = 0^a 1^e 0^(d-a-e), e = 6, d multiple of 2e.
For a word phi(x) (x in {0,1}^m) and a prefix cut c, F(c, x) = prod_{t < c/2} g(w_t, w_{c-1-t}) (left to right; the
centre letter of an odd prefix is ignored). Claim: F(c, x) depends only on (c, beta, N), where beta = bits of the
blocks within distance 1 of the cut block and of the centre block, and N = #{k < k' : x_k = x_k' = 1, runs of k and k'
overlap partially (0 < r < e) under t -> c-1-t}; moreover F = U * h^N * V with h depending only on c mod d.
Variant (Lemma Z'): optional 4th argument PER > 0 replaces the zero background by a random PER-periodic background C
(X0 = C, X1 = C with a run 1^(PER*e) at a multiple of PER).
Usage: python3 check_runalphabet-B2.py TRIALS M SEED [PER]   e.g. 30 9 1   or   6 7 3 2
"""
import sys, random, itertools
from itertools import permutations
P = list(permutations(range(3)))
def mul(p, q): return tuple(p[q[i]] for i in range(3))
ID = (0, 1, 2)
def main():
    trials, M, seed = map(int, sys.argv[1:4]); rng = random.Random(seed)
    per = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    e, d, a = 6, 24, 3
    if per:
        e, d, a = 6 * per, 24 * per, 2 * per
    bad = 0; checked = 0; formbad = 0
    for _ in range(trials):
        g = {(x, y): rng.choice(P) for x in (0, 1) for y in (0, 1)}
        if per:
            Cp = ''.join(rng.choice('01') for _ in range(per)) * (d // per)
            X = [Cp, Cp[:a] + '1' * e + Cp[a + e:]]
        else:
            X = ['0' * d, '0' * a + '1' * e + '0' * (d - a - e)]
        table = {}
        for x in itertools.product((0, 1), repeat=M):
            w = ''.join(X[b] for b in x)
            for c in range(3 * d, len(w) + 1):
                F = ID
                for t in range(c // 2):
                    F = mul(F, g[(int(w[t]), int(w[c - 1 - t]))])
                kc = min((c - 1) // d, M - 1); kz = ((c - 1) // 2) // d
                near = sorted({k for k in (kc - 1, kc, kc + 1, kz - 1, kz, kz + 1, 0) if 0 <= k < M})
                beta = tuple((k, x[k]) for k in near)
                N = 0; r0 = None
                for k in range(M):
                    for k2 in range(k + 1, M):
                        if x[k] and x[k2]:
                            lo1, hi1 = k * d + a, k * d + a + e
                            lo2, hi2 = c - 1 - (k2 * d + a + e - 1), c - 1 - (k2 * d + a) + 1
                            r = max(0, min(hi1, hi2) - max(lo1, lo2))
                            if 0 < r < e:
                                N += 1; r0 = r
                key = (c, beta, N % 6)
                checked += 1
                if key in table and table[key] != F: bad += 1
                table[key] = F
        # form check: for fixed (c, beta), consecutive N differ by a fixed right/left factor? test F(N)=U*h^N*V via
        # F(N+1)*F(N)^-1 constant in N (conjugation-free form U h^N V means F(N+1) F(N)^{-1} = U h U^{-1}).
        inv = lambda p: tuple(sorted(range(3), key=lambda i: p[i]))
        groups = {}
        for (c, beta, N), F in table.items(): groups.setdefault((c, beta), {})[N] = F
        for kk, dct in groups.items():
            ratios = {mul(dct[N + 1], inv(dct[N])) for N in dct if N + 1 in dct}
            if len(ratios) > 1: formbad += 1
    print(f"{checked} (word, cut) pairs; value conflicts given (c, beta, N mod 6): {bad}; form violations: {formbad}")
main()
