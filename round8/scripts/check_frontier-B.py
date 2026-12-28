#!/usr/bin/env python3
"""Agent B, round 8, wave 5: coverage frontier of the uniform certificate battery.
Battery (all sound, all CF as unions of fold grammars; see uniform-chords-B.md, builder.md, builder2.md):
  base: D, GB, RD, RGB, E1, UF4, CA, CR            (check_uniform-Fnp-B.py)
  CRrun: C_r on the run vector (r in {1,2,3,5,7}), even axes, consecutive chords (one short chord may sit between)
  ODD:  RD and C_r on run vectors with ODD axes (a-runs reflected onto b-runs)
  LV2:  for words whose runs are all <= 3: D, GB(B=3), UF3 and C_r applied to the pair word
        P = (a-run, b-run)_j over the finite alphabet {1,2,3}^2 (the coding is an injective code compatible with
        conjugation, so P primitive <=> w primitive)
Modes:  python3 check_frontier-B.py lyndon LMAX [LMIN] exhaustive over Lyndon words, prints escapes per length
        python3 check_frontier-B.py sound LMAX       all non-primitive words <= LMAX: must be accepted by none
"""
import sys, os, itertools
from math import gcd
here = os.path.dirname(os.path.abspath(__file__))
import importlib.util
spec = importlib.util.spec_from_file_location('U', os.path.join(here, 'check_uniform-Fnp-B.py'))
U = importlib.util.module_from_spec(spec); spec.loader.exec_module(U)

def runs(w): return U.runs(w)

def vc_chords(L, c, K):
    """chords of the reflection i -> c - i on Z_K in chord order (from centre c/2 outwards); c may be odd."""
    if c % 2 == 0:
        h = c // 2; pairs = [((h + t) % K, (h - t) % K) for t in range(1, K)]
    else:
        h = (c - 1) // 2; pairs = [((h + 1 + t) % K, (h - t) % K) for t in range(0, K)]
    seen = set(); order = []
    for i, j in pairs:
        if i == j: break
        k = frozenset((i, j))
        if k in seen: break
        seen.add(k); order.append((i, j))
    return order

def cr_on(L, axes, R=(1, 2, 3, 5, 7), short=2, M=1):
    K = len(L)
    for c in axes:
        order = vc_chords(L, c, K)
        mis = [k for k, (i, j) in enumerate(order) if L[i] != L[j]]
        r = len(mis)
        if r not in R: continue
        if r == 1: return True
        for u, v in zip(mis, mis[1:]):
            ok = v - u <= M + 1 and all(max(L[order[t][0]], L[order[t][1]]) <= short for t in range(u + 1, v))
            if ok:
                (i1, j1), (i2, j2) = order[u], order[v]
                if abs(L[i1] - L[j1]) != abs(L[i2] - L[j2]): return True
    return False

def dom_on(L, axes):
    K = len(L)
    for c in axes:
        order = vc_chords(L, c, K)
        Dv = [L[i] - L[j] for i, j in order]
        for s in (1, -1):
            if all(s * d <= 0 for d in Dv) and any(d != 0 for d in Dv):
                return True
    return False

def cert_CRrun(w):
    L = runs(w)
    return L is not None and cr_on(L, range(0, len(L), 2))

def cert_ODD(w):
    L = runs(w)
    if L is None: return False
    ax = range(1, len(L), 2)
    return dom_on(L, ax) or cr_on(L, ax)

def pairword(w):
    L = runs(w)
    if L is None: return None
    return [(L[2 * k], L[2 * k + 1]) for k in range(len(L) // 2)]

def cert_LV2(w, B=3):
    P = pairword(w)
    if P is None or max(max(p) for p in P) > B: return False
    n = len(P)
    if n < 2: return False
    code = {p: i for i, p in enumerate(sorted(set(itertools.product(range(1, B + 1), repeat=2))))}
    v = [code[p] for p in P]
    # dominance (any total order; use the code order) on all axes of Z_n, both directions
    if dom_on(v, range(n)): return True
    # bounded mismatch counting GB on P
    for c in range(n):
        m = sum(1 for i in range(n) if v[i] != v[(c - i) % n]) // 2; r = n - 2 * m
        if m >= 1 and (m <= 3 or r <= 3) and gcd(m, r) == 1: return True
    # unique factor of length <= 3 in P (finite alphabet: regular)
    vv = v + v[:3]
    for k in range(1, min(3, n) + 1):
        cnt = {}
        for i in range(n): f = tuple(vv[i:i + k]); cnt[f] = cnt.get(f, 0) + 1
        if 1 in cnt.values(): return True
    # C_r on P with |D| replaced by inequality of letters is not available (letters are not numbers): skip
    return False

def cert_CRM(w):
    """C_r on run vectors (even and odd axes), comparing two mismatched chords with at most M = 4 chords between,
    all of runs <= 3 (bounded finite information between the compared chords: still a CF fold)."""
    L = runs(w)
    return L is not None and cr_on(L, range(len(L)), short=3, M=4)

def cert_VCP(w, RMAX=7, M=4, short=3):
    """Cor. VC' (agent B, wave 6): on some run-vector axis exactly r <= RMAX mismatched chords, two of them with
    different |D| and at most M chords of runs <= short between them; and for every prime q | r with q <= r/2,
    q does not divide both #a and #b (a regular condition). Sound: a period with k = n/d forces k | r, k <= r/2,
    k | #a, k | #b."""
    L = runs(w)
    if L is None: return False
    na, nb = w.count('a'), w.count('b')
    K = len(L)
    for c in range(K):
        order = vc_chords(L, c, K)
        mis = [k for k, (i, j) in enumerate(order) if L[i] != L[j]]
        r = len(mis)
        if r < 2 or r > RMAX: continue
        if any(r % q == 0 and 2 * q <= r and na % q == 0 and nb % q == 0 for q in (2, 3, 5, 7)): continue
        for u, v in zip(mis, mis[1:]):
            if v - u <= M + 1 and all(max(L[order[t][0]], L[order[t][1]]) <= short for t in range(u + 1, v)):
                (i1, j1), (i2, j2) = order[u], order[v]
                if abs(L[i1] - L[j1]) != abs(L[i2] - L[j2]): return True
    return False

def is_pow(w, q):
    n = len(w)
    return n % q == 0 and w == w[n // q:] + w[:n // q]

def cert_PPC(w, K=6):
    """prime-power count moves (agent B, wave 8): some factor f, |f| <= K, has cyclic count c_f = q^e with
    q in {2, 3}, q^e <= 9, and w is not a q-th power. Sound: w = z^k forces k | c_f, so k is a power of q and w is
    a q-th power. CF: a regular language intersected with NonPow_q (NonSquare, NonCube are CF, devil.md)."""
    n = len(w); ww = w + w[:K]
    found = set()
    for k in range(1, min(K, n) + 1):
        c = {}
        for i in range(n): f = ww[i:i + k]; c[f] = c.get(f, 0) + 1
        found |= set(c.values())
    if found & {2, 4, 8} and not is_pow(w, 2): return True
    if found & {3, 9} and not is_pow(w, 3): return True
    return False

BATTERY = U.CF_CERTS + [('CRrun', cert_CRrun), ('ODD', cert_ODD), ('LV2', cert_LV2), ('CRM', cert_CRM), ('VCP', cert_VCP), ('PPC', cert_PPC)]

def lyndon(n):
    w = [-1]
    while w:
        w[-1] += 1
        m = len(w)
        if m == n: yield ''.join('ab'[c] for c in w)
        while len(w) < n: w.append(w[len(w) - m])
        while w and w[-1] == 1: w.pop()

def main():
    mode = sys.argv[1]; LMAX = int(sys.argv[2])
    if mode == 'sound':
        bad = cnt = 0
        for L in range(2, LMAX + 1):
            for d in range(1, L):
                if L % d: continue
                for t in itertools.product('ab', repeat=d):
                    z = ''.join(t); w = z * (L // d); cnt += 1
                    for nm, f in BATTERY:
                        if f(w): bad += 1; print('UNSOUND', nm, w)
        print('sound: %d periodic words (with repetitions) of length <= %d, accepted: %d' % (cnt, LMAX, bad))
        return
    import time
    LMIN = int(sys.argv[3]) if len(sys.argv) > 3 else 2
    for n in range(LMIN, LMAX + 1):
        t = time.time(); tot = 0; esc = []
        for w in lyndon(n):
            tot += 1
            if not any(f(w) for _, f in BATTERY): esc.append(w)
        print(n, tot, 'escape:', len(esc), esc[:8], '%.0fs' % (time.time() - t), flush=True)

if __name__ == '__main__':
    main()
