#!/usr/bin/env python3
"""Agent B, blockcert-B.md §3.3: the group-product even-linear language L_g = {u : prod_i g(u_i, u_{|u|-1-i}) = 1 in S3}
(product outside-in; g: {0,1}^2 -> S3 fixed) and its square L_g·L_g (a concatenation of two even-linear languages, like
NonSq). For random block alphabets B (|B| = 2, block length d) the script computes, per m, the largest minimal
certificate (Definition 2) over positive z in B^m, and the fraction of positive z. It also does this on the half-block
alphabet of Theorem EL.
Usage: python3 check_blockcert-group-B.py D MMAX NBALPH SEED   e.g. 6 7 20 1"""
import sys, random, itertools
from itertools import permutations
P = list(permutations(range(3))); IDX = {p: i for i, p in enumerate(P)}
def mul(a, b): return IDX[tuple(P[a][P[b][k]] for k in range(3))]
E = IDX[(0, 1, 2)]
GEN = {('0', '0'): IDX[(1, 0, 2)], ('0', '1'): IDX[(0, 2, 1)], ('1', '0'): IDX[(1, 2, 0)], ('1', '1'): E}
def prod_fold(u):
    g = E; n = len(u)
    for i in range(n // 2): g = mul(g, GEN[(u[i], u[n - 1 - i])])
    return g
def inLg(u): return prod_fold(u) == E
def inLL(w): return any(inLg(w[:c]) and inLg(w[c:]) for c in range(len(w) + 1))
def inLo(u): return len(u) % 2 == 1 and prod_fold(u) == E
def inOO(w): return any(inLo(w[:c]) and inLo(w[c:]) for c in range(1, len(w), 2))
def certs(B, m, member):
    words = list(itertools.product(range(len(B)), repeat=m))
    val = {z: member(''.join(B[i] for i in z)) for z in words}
    worst = -1
    for z in words:
        if not val[z]: continue
        for k in range(m + 1):
            if any(all(val[z2] for z2 in words if all(z2[i] == z[i] for i in I)) for I in itertools.combinations(range(m), k)):
                worst = max(worst, k); break
    return worst, sum(val.values()) / len(words)
def main():
    d, MMAX, NA, seed = map(int, sys.argv[1:5]); rng = random.Random(seed)
    for name, member in ({'only': (('L_g.L_g', inLL),), 'odd': (('Lodd.Lodd (cuts at odd offsets only)', inOO),)}.get(sys.argv[5] if len(sys.argv) > 5 else '', (('L_g', inLg), ('L_g.L_g', inLL)))):
        print('==', name)
        best = {m: [] for m in range(2, MMAX + 1)}
        for a in range(NA):
            X = ''.join(rng.choice('01') for _ in range(d)); Y = X
            while Y == X: Y = ''.join(rng.choice('01') for _ in range(d))
            for m in range(2, MMAX + 1): best[m].append(certs([X, Y], m, member))
        for m in range(2, MMAX + 1):
            ws = [w for w, f in best[m] if w >= 0]
            print('m=%d: over %d random B: min over B of worst cert %s, max %s, B with no positive word %d, B with all words positive %d'
                  % (m, NA, min(ws) if ws else '-', max(ws) if ws else '-', sum(1 for w, f in best[m] if w < 0), sum(1 for w, f in best[m] if f == 1.0)))
if __name__ == '__main__': main()
