#!/usr/bin/env python3
"""Which members of F(n,p) are certified by the known UNIFORM (n-independent, shift-invariant) CF certificates?
Agent B, round 8, wave 4. Stdlib. Independent re-implementation of the predicates of R4/reports/builder.md (D) and
builder2.md (GB, RD, RGB, ceilings G, RG), plus: E' (|#a-#b| = 1), UF4 (some factor of length <= 4 occurs exactly
once cyclically; regular).
Words: w = a b^{x_0} a b^{x_1} ... with x the F(n,p) vector, u-values >= 1 (and a separate run with 0 allowed).
Usage: python3 check_uniform-Fnp-B.py [sound] ; runtime ~2 min."""
import sys, itertools, random
from math import gcd
rnd = random.Random(4)

def fac(n):
    f = {}; q = 2
    while q * q <= n:
        while n % q == 0: f[q] = f.get(q, 0) + 1; n //= q
        q += 1
    if n > 1: f[n] = 1
    return f

def primitive_word(w):
    return (w + w).find(w, 1) == len(w)

# ---------- letter-level reflection dominance (builder Thm D): rotation v, v_i <= v_{n-1-i} (a<b) for i < n/2,
# strict somewhere; or v = X.Y with Y of that form.
def dom_linear(v):
    st = False
    L = len(v)
    for i in range(L // 2):
        x, y = v[i], v[L - 1 - i]
        if x > y: return False
        if x < y: st = True
    return st
def cert_D(w):
    n = len(w)
    for r in range(n):
        v = w[r:] + w[:r]
        if dom_linear(v) or (n >= 3 and dom_linear(v[1:])): return True
    return False

def axes_letters(w):
    n = len(w)
    for c in range(n):
        m = sum(1 for i in range(n) if w[i] == 'b' and w[(c - i) % n] == 'a')
        yield m
def cert_GB(w, B=3):
    n = len(w)
    for m in axes_letters(w):
        r = n - 2 * m
        if (m <= B or r <= B) and gcd(m, r) == 1: return True
    return False
def cert_G(w):
    n = len(w)
    return any(gcd(m, n) == 1 for m in axes_letters(w))

def runs(w):
    n = len(w)
    if len(set(w)) < 2: return None
    st = next(i for i in range(n) if w[i] != w[i - 1])
    v = w[st:] + w[:st]; R = []; i = 0
    while i < n:
        j = i
        while j < n and v[j] == v[i]: j += 1
        R.append(j - i); i = j
    return R
def cert_RD(w):
    L = runs(w)
    if L is None: return False
    K = len(L)
    for c in range(0, K, 2):
        for sg in (1, -1):
            st = False; ok = True
            for t in range(1, K // 2):
                i = (c // 2 + t) % K; x, y = L[i], L[(c - i) % K]
                if sg < 0: x, y = y, x
                if x > y: ok = False; break
                if x < y: st = True
            if ok and st: return True
    return False
def run_counts(w):
    L = runs(w)
    if L is None: return
    K = len(L)
    for c in range(0, K, 2):
        cnt = {}
        for i in range(K):
            d = L[i] - L[(c - i) % K]; cnt[d] = cnt.get(d, 0) + 1
        yield K, cnt
def cert_RGB(w, B=3):
    for K, cnt in run_counts(w):
        mm = (K - cnt.get(0, 0)) // 2; r = K - 2 * mm
        if mm >= 1 and (mm <= B or r <= B) and gcd(mm, r) == 1: return True
    return False
def cert_RG(w):
    for K, cnt in run_counts(w):
        if any(gcd(v, K) == 1 for v in cnt.values()): return True
    return False
def cert_E1(w):
    return abs(w.count('a') - w.count('b')) == 1
def cert_UF(w, K=4):
    n = len(w); ww = w + w[:K]
    for k in range(1, min(K, n) + 1):
        cnt = {}
        for i in range(n):
            f = ww[i:i + k]; cnt[f] = cnt.get(f, 0) + 1
        if 1 in cnt.values(): return True
    return False
def cert_CA(w, B=2):
    """C_adj (agent B, wave 4): run-level axis c (even: a-runs pair with a-runs), chords t = (c/2+t, c/2-t),
    t = 1..K/2-1, ordered from one fixed point to the other. Certificate: exactly two mismatched chords
    t1 < t2, with t2 - t1 <= 2 and the chord between them (if any) made of runs of length <= B, and
    |D(t1)| != |D(t2)|. Sound: on axis c the value classes of D are invariant under any period."""
    L = runs(w)
    if L is None: return False
    K = len(L)
    for c in range(0, K, 2):
        h = c // 2
        mis = [t for t in range(1, K // 2) if L[(h + t) % K] != L[(h - t) % K]]
        if len(mis) != 2: continue
        t1, t2 = mis
        if t2 - t1 > 2: continue
        if t2 - t1 == 2 and max(L[(h + t1 + 1) % K], L[(h - t1 - 1) % K]) > B: continue
        e1 = abs(L[(h + t1) % K] - L[(h - t1) % K]); e2 = abs(L[(h + t2) % K] - L[(h - t2) % K])
        if e1 != e2: return True
    return False

def gap_axes(x):
    """all reflections of Z_n acting on the gap vector x: list of chords (i, j) in chord order (from one centre
    outwards), fixed points omitted."""
    n = len(x); out = []
    for c2 in range(2 * n):
        if c2 % 2 == 0:
            h = c2 // 2; pairs = [((h + t) % n, (h - t) % n) for t in range(1, n)]
        else:
            h = (c2 - 1) // 2; pairs = [((h + 1 + t) % n, (h - t) % n) for t in range(0, n)]
        seen = set(); order = []
        for i, j in pairs:
            if i == j: break
            k = frozenset((i, j))
            if k in seen: break
            seen.add(k); order.append((i, j))
        out.append(order)
    return out

def cert_CR(w, R=(1, 2, 3, 5, 7)):
    """C_r (agent B, wave 4), gap level, for w in (ab*)+: some reflection has exactly r mismatched chords with
    r in R (r = 1 or r prime), and if r > 1 two mismatched chords that are consecutive in chord order have
    unequal |difference|. Sound: value classes of D are unions of orbits of any period, of size n/d | r."""
    if not w or w[0] != 'a': return False
    x = [len(t) for t in w[1:].split('a')]
    for order in gap_axes(x):
        mis = [k for k, (i, j) in enumerate(order) if x[i] != x[j]]
        r = len(mis)
        if r not in R: continue
        if r == 1: return True
        for u, v in zip(mis, mis[1:]):
            if v - u == 1:
                (i1, j1), (i2, j2) = order[u], order[v]
                if abs(x[i1] - x[j1]) != abs(x[i2] - x[j2]): return True
    return False

CF_CERTS = [('D', cert_D), ('GB', cert_GB), ('RD', cert_RD), ('RGB', cert_RGB), ('E1', cert_E1), ('UF4', cert_UF), ('CA', cert_CA), ('CR', cert_CR)]
CEIL = [('G', cert_G), ('RG', cert_RG)]

def Fvec(n, p, u, s=0):
    f = fac(n); a = f[p]; pa = p ** a; d = n // p
    def ty(i):
        i %= n
        if i == 0: return 1
        if i % d == 0: return 2
        if i % pa == 0: return 3
        return 4
    x = [0] * n
    for i in range(n): x[(s + i) % n] = u[ty(i) - 1]
    return x

def word(x): return ''.join('a' + 'b' * v for v in x)

def orders():
    out = set()
    for u in itertools.product(range(4), repeat=4):
        vals = sorted(set(u)); out.add(tuple(vals.index(t) for t in u))
    return sorted(out)

def sound_check(N=12):
    bad = 0; cnt = 0
    for L in range(1, N + 1):
        for t in itertools.product('ab', repeat=L):
            w = ''.join(t)
            if primitive_word(w): continue
            cnt += 1
            for nm, f in CF_CERTS + CEIL:
                if f(w): bad += 1; print('UNSOUND', nm, w)
    print('soundness: %d non-primitive words of length <= %d, accepted by some certificate: %d' % (cnt, N, bad))

def main():
    if len(sys.argv) > 1 and sys.argv[1] == 'sound':
        sound_check(int(sys.argv[2]) if len(sys.argv)>2 else 16); return
    res = {}
    for n in (30, 42, 60, 66, 70, 105, 210):
        for p in sorted(fac(n)):
            esc = []
            for u0 in orders():
                prim = (u0[0] != u0[2] or u0[1] != u0[3]) and (u0[0] != u0[1] or u0[2] != u0[3])
                if not prim: continue
                u = tuple(v + 1 for v in u0)          # values 1..4, no zero gaps
                w = word(Fvec(n, p, u))
                assert primitive_word(w)
                hit = [nm for nm, f in CF_CERTS if f(w)]
                if not hit:
                    ceil = [nm for nm, f in CEIL if f(w)]
                    esc.append((u0, ceil))
            res[(n, p)] = esc
            print('n=%d p=%d: %d of 70 primitive order types escape every uniform CF certificate; e.g. %s'
                  % (n, p, len(esc), esc[:4]), flush=True)
    # which order types escape for every (n,p)?
    common = None
    for k, esc in res.items():
        s = set(u for u, _ in esc)
        common = s if common is None else common & s
    print('order types escaping for every tested (n,p):', sorted(common))

if __name__ == '__main__':
    main()
