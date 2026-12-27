"""Checks for round7/reports/copygap-B.md (Agent B, wave 5). Standard library only. Runtime: about 30 s.
(A) Lemma I: for the twin-chain basis with x-ratios s, y-ratios t in {2,3}^{M-1}, a_l = 1, the index [Z^{2M} : ZV + W]
    equals prod(s) if s == t, and prod of s over the positions after the last disagreement otherwise. Exhaustive for M <= 6.
(B) Common zeros of chain forms: for periodic/structured families the shortest common zero (LLL, inf-norm of reduced basis)
    is bounded independently of M; for random families it is large. Evidence only."""
import itertools, math, random
from fractions import Fraction as F
def index(gens, n):
    A = [g[:] for g in gens]; det = 1; r = 0
    for c in range(n):
        while True:
            rows = [i for i in range(r, len(A)) if A[i][c] != 0]
            if not rows: return 0
            p = min(rows, key=lambda i: abs(A[i][c])); A[r], A[p] = A[p], A[r]
            done = True
            for i in range(r + 1, len(A)):
                if A[i][c]:
                    q = A[i][c] // A[r][c]; A[i] = [a - q * b for a, b in zip(A[i], A[r])]
                    if A[i][c]: done = False
            if done: break
        det *= abs(A[r][c]); r += 1
    return det
def basis(M, s, t):
    n = 2 * M; e = lambda i: [1 if j == i else 0 for j in range(n)]
    V = [e(0), [a + b for a, b in zip(e(0), e(M))]]
    for l in range(M - 1):
        V.append([a + s[l] * b for a, b in zip(e(l), e(l + 1))])
        V.append([a + t[l] * b for a, b in zip(e(M + l), e(M + l + 1))])
    return V
fails = 0; tot = 0
for M in range(2, 7):
    W = [[1 if j in (i, M + i) else 0 for j in range(2 * M)] for i in range(M)]
    for s in itertools.product([2, 3], repeat=M - 1):
        for t in itertools.product([2, 3], repeat=M - 1):
            idx = index(basis(M, s, t) + W, 2 * M)
            if s == t: pred = math.prod(s)
            else:
                last = max(l for l in range(M - 1) if s[l] != t[l]); pred = math.prod(s[last + 1:])
            tot += 1; fails += idx != pred
print("(A) Lemma I index formula: %d cases, %d failures" % (tot, fails)); assert fails == 0
def nu(r, M):
    v = [F(1)]
    for l in range(M - 1): v.append(-v[-1] / r[l])
    return v
def kernel(rows, M):
    A = [r[:] for r in rows]; piv = []; R = 0
    for col in range(M):
        p = next((i for i in range(R, len(A)) if A[i][col] != 0), None)
        if p is None: continue
        A[R], A[p] = A[p], A[R]; pv = A[R][col]; A[R] = [x / pv for x in A[R]]
        for i in range(len(A)):
            if i != R and A[i][col] != 0:
                f = A[i][col]; A[i] = [a - f * b for a, b in zip(A[i], A[R])]
        piv.append(col); R += 1
    B = []
    for f in [c for c in range(M) if c not in piv]:
        v = [F(0)] * M; v[f] = F(1)
        for i, pc in enumerate(piv): v[pc] = -A[i][f]
        d = 1
        for x in v: d = math.lcm(d, x.denominator)
        B.append([int(x * d) for x in v])
    return B
def lll(B, delta=F(3, 4)):
    B = [b[:] for b in B]; n = len(B); dot = lambda a, b: sum(x * y for x, y in zip(a, b))
    def gs():
        Bs = []; mu = [[F(0)] * n for _ in range(n)]
        for i in range(n):
            v = [F(x) for x in B[i]]
            for j in range(i):
                mu[i][j] = F(dot(B[i], Bs[j])) / dot(Bs[j], Bs[j]); v = [a - mu[i][j] * b for a, b in zip(v, Bs[j])]
            Bs.append(v)
        return Bs, mu
    Bs, mu = gs(); k = 1
    while k < n:
        for j in range(k - 1, -1, -1):
            q = round(mu[k][j])
            if q: B[k] = [a - q * b for a, b in zip(B[k], B[j])]; Bs, mu = gs()
        if dot(Bs[k], Bs[k]) >= (delta - mu[k][k - 1] ** 2) * dot(Bs[k - 1], Bs[k - 1]): k += 1
        else: B[k], B[k - 1] = B[k - 1], B[k]; Bs, mu = gs(); k = max(k - 1, 1)
    return B
def minzero(fam, M):
    B = lll(kernel([nu(f, M) for f in fam], M)); return min(max(abs(x) for x in b) for b in B)
per = lambda c, M: [3 if l % (c + 1) == c else 2 for l in range(M - 1)]
random.seed(1)
for M in (12, 20):
    a = minzero([per(c, M) for c in (0, 1, 3, 7)] + [[2] * (M - 1)], M)
    b = minzero([[random.choice([2, 3, 5]) for _ in range(M - 1)] for _ in range(6)], M)
    print("(B) M=%d: periodic family (5 forms) shortest reduced vector %d; random family (6 forms) %d" % (M, a, b))
print("all checks pass")
