#!/usr/bin/env python3
"""Checks for round7/reports/global-ply.md (standard library, a few seconds).
 A  Prop. 1 (multi-scale local family): coverage, avoidance, ply bound on boxes around two- and three-scale profiles
 B  Prop. 4 (bounded ratio languages): the constructed delta is a common zero of all chain forms
"""
import itertools, random
from fractions import Fraction as Fr
from math import ceil, lcm
random.seed(5)

def nu(r):                      # potential of a chain with ratios r: nu_1 = 1, nu_{l+1} = -nu_l / r_l
    v = [Fr(1)]
    for x in r: v.append(-v[-1]/x)
    return v

def coords(h, r):               # chain coordinates of h - 1 (shell orientation): lam, tau
    lam = [Fr(0)]*len(h)
    for l in range(len(h)-2, -1, -1): lam[l] = (h[l+1]-1-lam[l+1])/r[l]
    return lam[:len(h)-1], h[0]-1-lam[0]

def kernel_free(seqs, t, B):
    return not any(any(d) and all(sum(a*b for a, b in zip(nu(r), d)) == 0 for r in seqs)
                   for d in itertools.product(range(-B, B+1), repeat=t))

def family(t, B):
    pool = list(itertools.product((2, 3), repeat=t-1))
    for s in range(1, len(pool)+1):
        for _ in range(60):
            q = random.sample(pool, s)
            if kernel_free(q, t, B): return q

for omega, B in (((16, 60, 18, 62, 17), 2), ((16, 90, 20, 44, 93), 2), ((17, 18, 100, 40, 17), 2),
                 ((17, 18, 17, 18), 2), ((24, 26, 25, 24), 3)):
    M = len(omega); cls = {}; q0 = min(omega)
    assert q0 >= 16 and 8*B <= q0                       # hypotheses of Prop. 1
    for i, w in enumerate(omega): cls.setdefault(max(k for k in range(20) if q0*Fr(3, 2)**k <= w), []).append(i)
    assert Fr(3, 2)**(len(cls)-1) <= Fr(max(omega), q0)  # number of classes <= gamma
    for k, I in cls.items():
        Rk = ceil(q0*Fr(3, 2)**k)
        assert all(Rk <= omega[i] and omega[i]+B-1 <= 2*Rk-1 for i in I)
    fams = {k: family(len(I), B-1) for k, I in cls.items()}
    smax = sum(len(f) for f in fams.values()); mx = cnt = 0
    for h in itertools.product(range(B), repeat=M):
        for e in itertools.product(range(B), repeat=M):
            x = [w+a for w, a in zip(omega, h)]; y = [w+a for w, a in zip(omega, e)]
            ply = 0
            for k, I in cls.items():
                for r in fams[k]:
                    xs, ys = [x[i] for i in I], [y[i] for i in I]
                    (lx, tx), (ly, ty) = coords(xs, r), coords(ys, r)
                    assert min(lx+ly+[tx, ty]) >= 0
                    psi = sum(a*(p-q) for a, p, q in zip(nu(r), xs, ys))
                    assert psi == tx-ty
                    ply += psi != 0
            assert (ply > 0) == (x != y) and ply <= smax
            mx = max(mx, ply); cnt += 1
    print(f"A omega={omega} B={B}: {len(cls)} classes, {smax} forms, {cnt} points, max ply {mx}")

def check_bounded(ws, M, trials=300):
    L = lcm(*map(len, ws)); k = len(ws); C = []
    for w in ws:
        c = Fr(1)
        for x in w: c *= Fr(-1)/x
        C.append(c**(L//len(w)))
    P = [Fr(1)]
    for c in C:
        Q = [Fr(0)]*(len(P)+1)
        for i, a in enumerate(P): Q[i] -= a*c.numerator; Q[i+1] += a*c.denominator
        P = Q
    j = M//3
    for _ in range(trials):
        cut = sorted(random.sample([p for p in range(1, M-1) if not j-1 <= p <= j+k*L+1], k-1))
        sigma = []
        for i, w in enumerate(ws):
            lo = 0 if i == 0 else cut[i-1]; hi = M-1 if i == k-1 else cut[i]
            ph = random.randrange(len(w))
            sigma += [w[(p-lo+ph) % len(w)] for p in range(lo, hi)]
        v = nu(sigma)
        assert sum(P[t]*v[j+t*L] for t in range(len(P))) == 0
    return P
for ws in (((2,), (3,)), ((2, 3), (3,), (2, 2, 3)), ((Fr(3, 2), 2), (Fr(1, 2),), (4,))):
    P = check_bounded(ws, 80)
    print("B blocks", [tuple(map(str, w)) for w in ws], ": common zero with coefficients", [str(a) for a in P])
print("ALL CHECKS PASSED")
