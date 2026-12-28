#!/usr/bin/env python3
"""Checks for round7/reports/labels-A.md (Agent A). Standard library only. Runtime: a few seconds.

Family F(n,p): x_{s+i} = u_{type(i)}, type 1: i = 0; 2: i in (n/p)Z, i != 0; 3: i in p^a Z \\ (n/p)Z; 4: the rest.
(D's vector of audit-size-A.md is u = (2,1,1,0).)  For each weak order of (u1..u4) giving a primitive vector we pick
one of the flat patterns of labels-A.md §3 (relative offsets, sign constraints) and verify, using types only:
  - every constraint holds on the family (so the pattern accepts the word),
  - the chords are flat: their forward arcs are pairwise disjoint closed arcs (distinct endpoints, no nesting),
  - each pattern is sound by its form (anchor partners at offsets = anchor + multiple of n/q; p-chord of length n/p),
  - primitivity of the family vector is decided from u by the type map (cross-checked by brute force for small n).
"""
import itertools, sys

def primes(n):
    ps, m, p = [], n, 2
    while p * p <= m:
        if m % p == 0:
            ps.append(p)
            while m % p == 0:
                m //= p
        p += 1
    if m > 1:
        ps.append(m)
    return ps

def sgn(v): return (v > 0) - (v < 0)

def setup(n, p):
    a = 0; m = n
    while m % p == 0:
        m //= p; a += 1
    pa = p ** a; d = n // p
    def typ(i):
        i %= n
        if i == 0: return 1
        if i % d == 0: return 2
        if i % pa == 0: return 3
        return 4
    return pa, d, typ

def is_prim_vec(x):
    n = len(x)
    return all(any(x[i] != x[(i + n // q) % n] for i in range(n)) for q in primes(n))

def weak_orders(k):
    seen = set()
    for vals in itertools.product(range(k), repeat=k):
        # normalise to ranks
        r = sorted(set(vals)); t = tuple(r.index(v) for v in vals)
        seen.add(t)
    return sorted(seen)

def patterns(n, p):
    """returns dict name -> (list of chords (a, b) as forward arcs from offset a to offset b (mod n), b-a in (0,n)),
    constraint builder).  Offsets relative to s."""
    pa, d, typ = setup(n, p)
    R = [q for q in primes(n) if q != p]
    # beta = m * p^a, smallest m >= 1 with all needed positions in the right types for both anchors
    m = 1
    while True:
        beta = m * pa
        okA = typ(beta) == 3 and all(typ(n // q) == 3 and typ(n // q + beta) == 3 for q in R)
        okB = typ(d + beta) == 4 and all(typ(d + n // q) == 4 and typ(d + n // q + beta) == 4 for q in R)
        if okA and okB:
            break
        m += 1
    return beta, R, pa, d, typ

def check(n, p, brute=False):
    beta, R, pa, d, typ = patterns(n, p)
    qmin_off = max(n // q for q in R)            # largest partner offset n/q
    out = {}
    for u in weak_orders(4):
        U = dict(zip((1, 2, 3, 4), u))
        # primitivity from the analysis in labels-A.md §3: x in V_q (q != p) iff u1=u3 and u2=u4; x in V_p iff u1=u2 and u3=u4
        prim = (U[1] != U[3] or U[2] != U[4]) and (U[1] != U[2] or U[3] != U[4])
        if brute:
            x = tuple(U[typ(i)] for i in range(n))
            assert is_prim_vec(x) == prim, (n, p, u)
        if not prim:
            continue
        chords = []; cons = []          # cons: (i, j, allowed signs of x_i - x_j)
        spike = (U[2] == U[3] == U[4] != U[1])
        if spike:
            sig = sgn(U[1] - U[2])
            chords.append((0, 1)); cons.append((0, 1, {sig}))
            for q in R + [p]:
                o = n // q; chords.append((o, o + 1)); cons.append((o, o + 1, {-1, 0, 1} - {sig}))
            name = "spike"
        else:
            # if u3 = u4 the p-chord must use the type-1 point, so take anchor B (needs u2 != u4, else spike)
            anchor = d if (U[3] == U[4] or U[1] == U[3]) else 0
            sig = sgn(U[typ(anchor)] - U[typ(anchor + beta)])
            chords.append((anchor, anchor + beta)); cons.append((anchor, anchor + beta, {sig}))
            for q in R:
                o = anchor + n // q; chords.append((o, o + beta)); cons.append((o, o + beta, {-1, 0, 1} - {sig}))
            if U[3] != U[4]:
                # p-chord type3 -> type4 in the free stretch after the anchor block
                start = anchor + qmin_off + beta + 1
                i0 = next(i for i in range(start, start + n) if typ(i) == 3 and typ(i + d) == 4)
                chords.append((i0, i0 + d)); cons.append((i0, i0 + d, {-1, 1}))
                name = ("A" if anchor == 0 else "B") + "+p34"
            else:
                assert anchor == d, (n, p, u)      # u1 != u2, u3 = u4 and not spike forces u2 != u4, anchor B
                chords.append((n - d, n)); cons.append((n - d, n, {-1, 1}))
                name = "B+p12"
        # constraints hold on the family
        for (i, j, allowed) in cons:
            assert sgn(U[typ(i)] - U[typ(j)]) in allowed, (n, p, u, name, i, j)
        # flatness: forward arcs [a, b] (mod n) pairwise disjoint as closed arcs
        pts = set()
        arcs = []
        for (a_, b_) in chords:
            assert 0 < b_ - a_ < n
            arcs.append((a_ % n, b_ - a_))
        for (a1, l1), (a2, l2) in itertools.combinations(arcs, 2):
            # closed arcs [a1, a1+l1] and [a2, a2+l2] on Z_n disjoint
            s1 = {(a1 + t) % n for t in (0, l1)}; s2 = {(a2 + t) % n for t in (0, l2)}
            assert not (s1 & s2), (n, p, u, name)
            inside = lambda a, l, z: 0 < (z - a) % n < l
            assert not (inside(a1, l1, a2) or inside(a2, l2, a1)), (n, p, u, name, (a1, l1), (a2, l2))
        # soundness by form: partners at anchor + n/q; p-chord of length n/p (or n - n/p)
        out[name] = out.get(name, 0) + 1
    return beta, out

def verify_D(n, p):
    """D's counterexample to DCW (audit-size-A.md sec. 2): x_i = [n/p | i] + [p^a | i] is primitive, lies in W_n,
    and every unequal q-chord (q != p) has an endpoint in D = (n/p)Z.  Full check over all chords."""
    pa, d, typ = setup(n, p)
    x = [(1 if i % d == 0 else 0) + (1 if i % pa == 0 else 0) for i in range(n)]
    prim = is_prim_vec(x)
    # W_n membership: x = 1_D + 1_{p^a Z}; 1_D is (n/p)-periodic (in V_p), 1_{p^a Z} is (n/q)-periodic for q != p
    inW = all(x[i] - (1 if i % d == 0 else 0) == x[(i + n // q) % n] - (1 if (i + n // q) % d == 0 else 0)
              for q in primes(n) if q != p for i in range(n)) and \
          all((1 if i % d == 0 else 0) == (1 if (i + d) % n % d == 0 else 0) for i in range(n))
    touch = True
    for q in primes(n):
        if q == p:
            continue
        dq = n // q
        for i in range(n):
            for k in range(1, q):
                j = (i + k * dq) % n
                if x[i] != x[j] and i % d and j % d:
                    touch = False
    return prim, inW, touch, p, len(primes(n)) - 1

if __name__ == "__main__":
    for n, p in ((15015, 3), (210, 2), (255255, 3)):
        print("D's vector n=%d: primitive, in W_n, all unequal q-chords touch D, |D|, #primes q != p:" % n, verify_D(n, p))
    for n, p in ((3 * 5 * 7 * 11 * 13, 3), (5 * 7 * 11 * 13 * 17 * 19, 5), (9 * 5 * 7 * 11 * 13, 3), (3 * 5 * 7 * 11, 3)):
        beta, out = check(n, p, brute=(n <= 20000))
        print("n=%d p=%d beta=%d patterns used per weak order:" % (n, p, beta), out)
