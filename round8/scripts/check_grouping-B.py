#!/usr/bin/env python3
"""Agent B, round 8, wave 8: grouping (substitution) moves for two-valued block words (family O1).
Move G_q (q fixed): w in (ab*)+ with n blocks, q | n; some rotation (cut at a block start) whose label word
lambda_i = rel(x_{qi}, x_{qi+1}) in {=,<,>} (i = 0..n/q-1) has a factor of length <= 4 occurring exactly once
cyclically; and (q^2 | n  or  #b not divisible by q).  Sound (Prop. G of grouping-B.md).
CF: sigma_q(C) with sigma_q(=) = {a b^x a b^x (ab*)^(q-2)}, sigma_q(<), sigma_q(>) CF, C regular; intersected with a
regular condition on #a, #b mod q^2.
Modes: sound LMAX (all binary words <= LMAX; default 22) / o1 PMAX (coverage of block images of u(p,R)).
"""
import sys, itertools
from math import gcd
QS = (2, 3, 5, 7)

def blocks(w):
    if 'a' not in w: return None
    r = w.index('a'); v = w[r:] + w[:r]
    return [len(t) for t in v[1:].split('a')]

def unique_factor(s, K=4):
    n = len(s); ss = s * 3
    for k in range(1, min(K, n) + 1):
        c = {}
        for i in range(n): f = ss[i:i + k]; c[f] = c.get(f, 0) + 1
        if 1 in c.values(): return True
    return False

def rel(x, y): return '=' if x == y else ('<' if x < y else '>')

def cert_G(x, nb, qs=QS):
    n = len(x)
    for q in qs:
        if n % q or n < 2 * q: continue
        if not (n % (q * q) == 0 or nb % q != 0): continue
        for s in range(q):           # rotations by s blocks (others are equivalent up to label rotation)
            lam = ''.join(rel(x[(s + q * i) % n], x[(s + q * i + 1) % n]) for i in range(n // q))
            if unique_factor(lam): return True
    return False

def cert_G2(x, qs=QS):
    """G'_q (wave 8b): q | n; label word lambda (groups at a rotation s) has a factor of length <= 4 occurring once;
    and (q^2 | n or B_0 != B_1), where B_t = sum of x_i over block indices i = s + t (mod q)."""
    n = len(x)
    for q in qs:
        if n % q or n < 2 * q: continue
        for s in range(q):
            lam = ''.join(rel(x[(s + q * i) % n], x[(s + q * i + 1) % n]) for i in range(n // q))
            if not unique_factor(lam): continue
            if n % (q * q) == 0: return True
            B0 = sum(x[(s + q * i) % n] for i in range(n // q)); B1 = sum(x[(s + q * i + 1) % n] for i in range(n // q))
            if B0 != B1: return True
    return False

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else 'sound'
    if mode == 'sound':
        LMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 22
        bad = cnt = 0
        for L in range(2, LMAX + 1):
            for d in range(1, L):
                if L % d: continue
                for t in itertools.product('ab', repeat=d):
                    w = ''.join(t) * (L // d); x = blocks(w)
                    if x is None: continue
                    cnt += 1
                    if cert_G(x, w.count('b')): bad += 1; print('UNSOUND', w)
                    if cert_G2(x): bad += 1; print('UNSOUND G2', w)
        print('sound: %d periodic words <= %d tested, accepted %d' % (cnt, LMAX, bad))
        import random
        rnd = random.Random(8); bad2 = 0; T = 200000
        for _ in range(T):
            d = rnd.randrange(1, 31); k = rnd.choice([2, 3, 4, 5, 6, 7, 9, 10, 14, 15])
            m = rnd.choice([2, 3, 6])
            z = [rnd.randrange(0, m) for _ in range(d)]
            x = z * k
            if cert_G(x, sum(x)) or cert_G2(x): bad2 += 1; print('UNSOUND random', z, k)
        print('sound: %d random periodic gap vectors (n <= 450 blocks), accepted %d' % (T, bad2))
    else:
        PMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 31
        AB = [(4, 5), (5, 4), (3, 9), (2, 2 + 210), (7, 7 + 2 * 3 * 5 * 7 * 11 * 13)]
        tot = cov = cov2 = 0; esc = []; esc2 = []
        for p in range(2, PMAX + 1):
            for R in range(p + 1, PMAX + 1):
                if gcd(p, R) != 1: continue
                n = p * R; A = [i % p == 0 or i % R == 0 for i in range(n)]
                for al, be in AB:
                    x = [al if A[i] else be for i in range(n)]
                    nb = sum(x); tot += 1
                    if cert_G(x, nb): cov += 1
                    else: esc.append((p, R, al, be))
                    if cert_G2(x): cov2 += 1
                    elif any(n % q == 0 for q in QS): esc2.append((p, R, al, be))
        print('O1 block images: %d tested, covered by G_q (q in %s): %d' % (tot, QS, cov))
        sq = [e for e in esc if all(((e[0] * e[1]) % (q * q)) for q in QS)]
        small = [e for e in esc if any((e[0] * e[1]) % q == 0 for q in QS)]
        print('escapes: %d; with n divisible by a prime q <= 7: %d; examples %s' % (len(esc), len(small), esc[:8]))
        nosmall = sum(1 for p in range(2, PMAX + 1) for R in range(p + 1, PMAX + 1) if gcd(p, R) == 1 and all((p * R) % q for q in QS)) * len(AB)
        print("G'_q: covered %d; escapes with some q <= 7 dividing n: %d %s; instances with no prime <= 7 in n: %d" % (cov2, len(esc2), esc2[:5], nosmall))

if __name__ == '__main__':
    main()
