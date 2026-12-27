#!/usr/bin/env python3
"""Checks for round7/reports/shell-cover-barrier.md (standard library, a few seconds).
 A  the kernel lemma: claims (i) and (ii), exhaustively for small data
 B  the explicit pieces: non-crossing, entries sum <= 4, offsets <= 10M, avoid the diagonal, cover the shell
"""
import itertools, random
from fractions import Fraction as Fr
from math import floor, log2, ceil
random.seed(3)

def Ts(t, r):                       # T_M = t_M, T_l = t_l - T_{l+1}/r_l ; returns T_1..T_M
    T = [Fr(t[-1])]
    for l in range(len(t)-2, -1, -1): T.append(t[l]-T[-1]/r[l])
    return T[::-1]

n = 0
for M, B in ((2, 6), (3, 4), (4, 2)):                    # (i)
    for t in itertools.product(range(-B, B+1), repeat=M):
        if not t[-1]: continue
        for r in itertools.product((2, 3), repeat=M-2):
            assert sum(Ts(t, r+(x,))[0] == 0 for x in (2, 3)) <= 1; n += 1
for B in (1, 2, 3):                                      # (ii)
    J = ceil(log2(4*B))
    for T0 in range(1, 2*B+1):
        for t in itertools.product(range(-B, B+1), repeat=J-1):
            ok = 0
            for r in itertools.product((2, 3), repeat=J):
                T = T0; good = True
                for i, x in enumerate(r):
                    if T % x: good = False; break
                    if i < J-1: T = t[i]-T//x
                ok += good
            assert 2*ok <= 2**J; n += 1
print("A ok,", n, "cases")

def kernel_free(seqs, M, B):
    return not any(any(t) and all(Ts(t, r)[0] == 0 for r in seqs) for t in itertools.product(range(-B, B+1), repeat=M))
def pick(M, B):
    pool = list(itertools.product((2, 3), repeat=M-1))
    for s in range(1, len(pool)+1):
        for _ in range(50):
            seqs = random.sample(pool, s)
            if kernel_free(seqs, M, B): return seqs
for M, R in ((2, 2), (2, 5), (3, 2), (3, 4), (4, 2)):
    seqs = pick(M, R-1)
    if seqs is None: print("B skip, no kernel-free family: M =", M, "R =", R); continue
    e = lambda *p: tuple(sum(c for i, c in p if i == j) for j in range(2*M))
    gens = {}
    for k, r in enumerate(seqs):
        for sg in (1, -1):
            S = [e((0, 1), (M, 1))]+[e((o+l, 1), (o+l+1, r[l])) for o in (0, M) for l in range(M-1)]+[e((0 if sg > 0 else M, 1))]
            assert all(sum(v) <= 4 for v in S)
            sup = [tuple(i for i, x in enumerate(v) if x) for v in S if sum(map(bool, v)) == 2]
            assert not any(a < c < b < d for (a, b), (c, d) in itertools.permutations(sup, 2))
            gens[k, sg] = S
    def rep(z, k):                                  # sign of psi and coordinates of z-1 in the generators
        r = seqs[k]; out = []
        for h in (z[:M], z[M:]):
            lam = [Fr(0)]*M
            for l in range(M-2, -1, -1): lam[l] = (h[l+1]-1-lam[l+1])/r[l]
            out.append((h[0]-1-lam[0], lam[:M-1]))
        (tx, lx), (ty, ly) = out
        assert tx-ty == Ts([a-b for a, b in zip(z[:M], z[M:])], r)[0]
        return (tx > ty)-(tx < ty), [min(tx, ty)]+lx+ly+[abs(tx-ty)]
    pieces = {}; mx = cnt = 0
    for z in itertools.product(range(R, 2*R), repeat=2*M):
        ply = 0
        for k in range(len(seqs)):
            sg, co = rep(z, k)
            assert min(co) >= 0
            if not sg: continue
            S = gens[k, sg]; q = [floor(c) for c in co]
            if co[-1] == q[-1]: q[-1] -= 1
            c = tuple(z[i]-sum(a*v[i] for a, v in zip(q, S)) for i in range(2*M))
            assert min(q) >= 0 and min(c) >= 1 and sum(c) <= 10*M and rep(c, k)[0] == sg
            pieces.setdefault((k, sg), set()).add(c); ply += 1
        assert (ply > 0) == (z[:M] != z[M:]); mx = max(mx, ply); cnt += 1
    print(f"B M={M} shell [{R},{2*R}): {cnt} points, {len(seqs)} potentials, {sum(map(len, pieces.values()))} pieces, max ply {mx}")
print("ALL CHECKS PASSED")
