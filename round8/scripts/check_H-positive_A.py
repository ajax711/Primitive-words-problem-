#!/usr/bin/env python3
"""A3 (Round 8), H-positive-A.md. Needs numpy.
H (C's family, wfc-C.md sec. 5, token level): x in {0,1}^m random with x = A p 01 s B p 10 s C (|p| = |s| = 6),
x' = A p 10 s B p 01 s C, v = x x' (2m tokens); the word is prod a^{L + D v_i} b.
Modes:
  cover M1,M2,... SEED TRIALS   per size: #words with a count-1 window-1 pattern on some axis (WFC(1,1));
                                #words with NonSq-compatible CE(+-2) (alpha c_f - beta c_g = +-2, |f|,|g| <= 3 token factors, alpha,beta <= 3);
                                #words with FD1 (some axis, two window-1 patterns whose counts differ by exactly 1)
  sound TRIALS                  FD1 on random periodic vectors (exponent >= 2): must never fire (Lemma W)
  LT NMAX                       Lemma T exponent set: brute force on a^i b^j c b^j' a^i' (i+j = i'+j' <= NMAX)
Runtime: 'cover 200,800,1600 1 4' ~ 5 s; 'sound 300' ~ 5 s; 'LT 40' ~ 2 s.
"""
import sys, random
import numpy as np
from itertools import product
def hword(m, K, rng):
    x = [rng.randint(0, 1) for _ in range(m)]
    p = [rng.randint(0, 1) for _ in range(K)]; s = [rng.randint(0, 1) for _ in range(K)]
    s1 = rng.randint(K, m // 2 - K - 3); s2 = rng.randint(m // 2 + K, m - K - 3)
    for st, mid in ((s1, [0, 1]), (s2, [1, 0])):
        x[st - K:st] = p; x[st:st + 2] = mid; x[st + 2:st + 2 + K] = s
    xp = list(x); xp[s1:s1 + 2] = [1, 0]; xp[s2:s2 + 2] = [0, 1]
    return np.array(x + xp, dtype=np.int64)
def foldcounts(v, W=1):
    n = len(v); idx = np.arange(n); res = []
    for t in range(n):
        c = np.sign(v - v[(t - idx) % n]); code = np.zeros(n, dtype=np.int64)
        for u in range(-W, W + 1): code = code * 3 + (np.roll(c, -u) + 1)
        res.append(np.bincount(code, minlength=3 ** (2 * W + 1)))
    return np.array(res)
def fd1(C):
    zero = (C.shape[1] - 1) // 2
    for row in C:
        vals = set(int(a) for k, a in enumerate(row) if k != zero and a > 0)
        if any(a + 1 in vals for a in vals): return True
    return False
def ce2(v):
    n = len(v); cs = []
    for L in (1, 2, 3):
        d = {}
        for i in range(n):
            f = tuple(int(v[(i + j) % n]) for j in range(L)); d[f] = d.get(f, 0) + 1
        cs += [d.get(f, 0) for f in product((0, 1), repeat=L)]
    return any(abs(al * a - be * b) == 2 for a in cs for b in cs for al in (1, 2, 3) for be in (1, 2, 3))
def cover(ms, seed, trials):
    rng = random.Random(seed)
    for m in ms:
        r = [0, 0, 0]
        for _ in range(trials):
            v = hword(m, 6, rng); C = foldcounts(v)
            r[0] += bool((C == 1).any()); r[1] += ce2(v); r[2] += fd1(C)
        print(f"2m={2*m}: {trials} words; WFC(1,1) {r[0]}; CE(+-2) {r[1]}; FD1 {r[2]}", flush=True)
def sound(trials):
    rng = random.Random(5); bad = 0
    for _ in range(trials):
        d = rng.randint(1, 30); k = rng.randint(2, 6); al = rng.randint(2, 3)
        u = [rng.randrange(al) for _ in range(d)]
        v = np.array(u * k, dtype=np.int64)
        if fd1(foldcounts(v)): bad += 1
    print("sound: periodic vectors", trials, "FD1 fired", bad)
def LT(NMAX):
    # x = a^i b^j, y = b^j' a^i', chords x_s vs y_{|y|-1-s}; condition #equal = #unequal
    bad = 0; cnt = 0
    for i in range(0, NMAX + 1):
        for j in range(0, NMAX + 1 - i):
            for i2 in range(0, i + j + 1):
                j2 = i + j - i2
                x = 'a' * i + 'b' * j; y = 'b' * j2 + 'a' * i2; yr = y[::-1]
                eq = sum(1 for s in range(len(x)) if x[s] == yr[s]); ne = len(x) - eq
                member = (eq == ne)
                pred = (i >= i2 and i == 2 * i2 + j and j2 == i2 + 2 * j) or (i < i2 and i2 == 2 * i + j2 and j == i + 2 * j2)
                cnt += member; bad += (member != pred)
    print("LT: members", cnt, "formula mismatches", bad)
if __name__ == '__main__':
    if sys.argv[1] == 'cover': cover([int(a) for a in sys.argv[2].split(',')], int(sys.argv[3]), int(sys.argv[4]))
    elif sys.argv[1] == 'sound': sound(int(sys.argv[2]))
    else: LT(int(sys.argv[2]))
