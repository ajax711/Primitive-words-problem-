#!/usr/bin/env python3
"""C wave 7 (wfc-C.md). Standard library only.
Lemma W (windowed fold counts): for an axis t of Z_q put cmp_i = sign(v_i - v_{t-i}); the count of every window
pattern (cmp_{i+u})_{|u|<=W} is divisible by the exponent of v.  Certificate WFC(W,R): some axis t where the gcd of
the pattern counts that are <= R is coprime to q.
Modes:
  sound QMAX W R      all non-primitive vectors over {0,1,2} of length <= QMAX and binary up to 2*QMAX: none certified
  fam                 F_dbl, F_id (run level, W = 0, 1) and O1 (letter level, W = 1, R = 6)
  cover NMAX W R      all binary words of length <= NMAX: primitive ones covered by CE_strict(3) or WFC(W,R)
Runtime: 'sound 10 1 6' ~ 5 s; 'fam' ~ 20 s; 'cover 16 1 6' ~ 1 min.
"""
import sys, itertools
from math import gcd
def sgn(x): return (x > 0) - (x < 0)
def is_prim(v):
    q = len(v); return all(v != v[d:] + v[:d] for d in range(1, q) if q % d == 0)
def wfc(v, W, R, want=False):
    q = len(v)
    for t in range(q):
        cmp = [sgn(v[i] - v[(t - i) % q]) for i in range(q)]
        if not any(cmp): continue
        cnt = {}
        for i in range(q):
            P = tuple(cmp[(i + u) % q] for u in range(-W, W + 1))
            if any(P): cnt[P] = cnt.get(P, 0) + 1
        g = 0
        for c in cnt.values():
            if c <= R: g = gcd(g, c)
        if g and gcd(g, q) == 1: return (t, sorted(cnt.values())) if want else True
    return None if want else False
def ce_strict(w, K=3, R=6):
    n = len(w); vals = []; gs = 0
    for t in range(1, K + 1):
        c = {}
        for i in range(n):
            f = tuple(w[(i + s) % n] for s in range(t)); c[f] = c.get(f, 0) + 1
        for x in c.values():
            vals.append(x)
            if x <= R: gs = gcd(gs, x)
    if gs and gcd(gs, n) == 1: return True
    return any(abs(a * x - b * y) == 1 for x in vals for y in vals for a in (1, 2, 3) for b in (1, 2, 3))
def fdbl(j, L=3, D=6, E=12): return [L + D * (i % (2 * j) == 0) + E * (i % (3 * j) == 1) for i in range(6 * j)]
def fid(j, e0, L=3, D=6):
    S = set(range(0, 6 * j, 2 * j)) | {e0 % (6 * j), (e0 + 3 * j) % (6 * j)}
    return [L + D * (i in S) for i in range(6 * j)]
def main():
    mode = sys.argv[1]
    if mode == 'sound':
        Q, W, R = map(int, sys.argv[2:5]); tot = bad = 0
        for q in range(2, Q + 1):
            for v in itertools.product(range(3), repeat=q):
                v = list(v)
                if is_prim(v): continue
                tot += 1; bad += wfc(v, W, R)
        for n in range(2, 2 * Q + 1):
            for d in range(1, n):
                if n % d: continue
                for z in itertools.product((0, 1), repeat=d):
                    v = list(z) * (n // d); tot += 1; bad += wfc(v, W, R) or ce_strict(v)
        print('sound: %d non-primitive vectors tested, certified %d' % (tot, bad))
    elif mode == 'fam':
        for W in (0, 1):
            m1 = [j for j in range(2, 21) if not wfc(fdbl(j), W, 6)]
            m2 = [(j, e) for j in range(2, 21) for e in (1, max(1, j // 2)) if is_prim(fid(j, e)) and not wfc(fid(j, e), W, 6)]
            print('W=%d: F_dbl uncovered j %s; F_id uncovered (j,e0) %s' % (W, m1, m2))
        miss = []
        for p in (5, 7, 11, 13):
            for R2 in range(p + 1, p + 9):
                if gcd(p, R2) != 1: continue
                v = [1 if (i % p == 0 or i % R2 == 0) else 0 for i in range(p * R2)]
                if not wfc(v, 1, 6): miss.append((p, R2))
        print('O1 u(p,R) letter level, W=1, R=6: uncovered', miss)
        # A's O1* (o1star-A.md), token level: the token values only enter through signs, so v = 1_{pZ u RZ}.
        # Prop O1*-W: axis 1, window 1, every pattern count <= 2, odd number of tokens.
        bad = []; tot = 0
        for p in range(3, 30):
            for R2 in range(p + 1, 60):
                if gcd(p, R2) != 1 or (p * R2) % 2 == 0: continue
                v = [1 if (i % p == 0 or i % R2 == 0) else 0 for i in range(p * R2)]
                cmp = [sgn(v[i] - v[(1 - i) % len(v)]) for i in range(len(v))]
                cnt = {}
                for i in range(len(v)):
                    P = tuple(cmp[(i + u) % len(v)] for u in (-1, 0, 1))
                    if any(P): cnt[P] = cnt.get(P, 0) + 1
                tot += 1
                if not any(c <= 2 for c in cnt.values()): bad.append((p, R2))
        print("O1* token level, axis 1, W=1, a pattern with count <= 2:", tot, "cases (3<=p<30, p<R<60, pR odd), failures", bad)
    elif mode == 'battery':
        import os, importlib.util
        here = os.path.dirname(os.path.abspath(__file__))
        def load(name, fn):
            spec = importlib.util.spec_from_file_location(name, os.path.join(here, fn)); m = importlib.util.module_from_spec(spec)
            sv = sys.argv; sys.argv = [fn]; spec.loader.exec_module(m); sys.argv = sv; return m
        B = load('B', 'check_frontier-B.py'); A = load('A', 'check_derivedfold_A.py')
        for j in (2, 3, 4, 5, 6, 7, 10):
            for (L, D, E) in ((3, 6, 12), (3, 12, 6), (3, 30, 60), (3, 6, 6), (4, 12, 12), (3, 30, 30)):
                w = ''.join('a' * x + 'b' for x in fdbl(j, L, D, E)); ws = w.translate(str.maketrans('ab', 'ba'))
                hb = [nm for nm, f in B.BATTERY if f(w) or f(ws)]
                ha = A.in_sandwich(w) or A.in_sandwich(ws)
                print(j, (L, D, E), 'B battery:', hb, 'A derived folds:', ha, 'WFC(1,6) run level:', wfc(fdbl(j, L, D, E), 1, 6), flush=True)
    elif mode == 'u2':
        tot = ok = 0
        for p, q in ((5, 7), (5, 11), (7, 11), (5, 13), (7, 13), (11, 13)):
            for N in range(3, 8):
                n = p * q * N
                for r in range(1, n // q):
                    if (2 * r) % N == 0: continue
                    M = sorted(set(range(0, n, n // p)) | set(range(r, n, n // q)))
                    if len(M) != p + q: continue
                    gaps = [(M[(k + 1) % len(M)] - M[k]) % n for k in range(len(M))]
                    tot += 1; ok += wfc(gaps, 1, 2)
        print("A's U2, token level, WFC(1,2): certified", ok, "of", tot)
    elif mode == 'cover':
        N, W, R = map(int, sys.argv[2:5])
        for n in range(2, N + 1):
            esc = 0
            for w in itertools.product((0, 1), repeat=n):
                w = list(w)
                if w != min(w[r:] + w[:r] for r in range(n)) or not is_prim(w): continue
                if not (ce_strict(w) or wfc(w, W, R)): esc += 1
            print(n, 'escapes', esc, flush=True)
if __name__ == '__main__': main()
