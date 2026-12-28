#!/usr/bin/env python3
"""Round 8, agent A, wave 2: difference anchors (route A8-1).
Standard library only. Runtime: about 1-2 minutes.

DA(r, beta, s) pattern on a gap vector x in N^n (indices mod n), r a prime of n, d = n/r:
  gadget   : D(s) != D(s+d), where D(t) = x_t - x_{t+beta}
  locals   : for every prime q != r of n:  x_{s+n/q} = x_{s+n/q+beta}  and
             x_{s+d+n/q} = x_{s+d+n/q+beta}
Soundness (proof in report): r-periodic x gives D(s)=D(s+d); q-periodic x gives
D(s)=D(s+n/q)=0 and D(s+d)=D(s+d+n/q)=0.
Flatness: the arcs [o, o+beta] (offsets from s, mod n) of the four gadget points and all
local equalities are pairwise disjoint, and no local arc meets {0..beta} or {d..d+beta}
(so every local arc lies strictly inside or strictly outside the gadget arc [0, d+beta]).
"""
import itertools, random, sys

def primes(n):
    ps, m, p = [], n, 2
    while p * p <= m:
        if m % p == 0:
            ps.append(p)
            while m % p == 0: m //= p
        p += 1
    if m > 1: ps.append(m)
    return ps

def primitive(x):
    n = len(x)
    return all(any(x[i] != x[(i + n // p) % n] for i in range(n)) for p in primes(n))

def da_offsets(n, r, beta):
    d = n // r
    locs = []
    for q in primes(n):
        if q != r:
            locs.append(n // q); locs.append((d + n // q) % n)
    return d, locs

def da_flat(n, r, beta):
    d, locs = da_offsets(n, r, beta)
    arcs = [0, d] + locs
    cover = {}
    for k, o in enumerate(arcs):
        for t in range(beta + 1):
            pos = (o + t) % n
            if pos in cover: return False
            cover[pos] = k
    # disjointness of closed arcs gives laminarity w.r.t. the gadget arc [0, d+beta]
    return True

def da_holds(x, r, beta, s):
    n = len(x)
    d, locs = da_offsets(n, r, beta)
    D = lambda t: x[t % n] - x[(t + beta) % n]
    if D(s) == D(s + d): return False
    return all(x[(s + o) % n] == x[(s + o + beta) % n] for o in locs)

def da_any(x, r, beta):
    return any(da_holds(x, r, beta, s) for s in range(len(x)))

def test_soundness():
    # exhaustive for small n over entries {0,1,2}; random for larger n
    bad = 0; tested = 0
    for n in (6, 10, 12, 14, 15):
        for r in primes(n):
            for beta in range(1, n):
                for xs in itertools.product(range(3), repeat=n) if 3 ** n <= 600000 else []:
                    for s in (0,):           # rotation invariance: s = 0 suffices
                        if da_holds(xs, r, beta, s):
                            tested += 1
                            if not primitive(xs): bad += 1
    print("soundness exhaustive (n in 6,10,12; entries<3; all r, beta):", tested, "satisfying,", bad, "non-primitive")
    rnd = random.Random(1)
    t2 = b2 = 0
    for n in (30, 60, 210):
        for _ in range(3000):
            x = [rnd.randrange(3) for _ in range(n)]
            # plant: make locals hold for a random pattern, then test
            r = rnd.choice(primes(n)); beta = rnd.randrange(1, n); s = rnd.randrange(n)
            d, locs = da_offsets(n, r, beta)
            for o in locs: x[(s + o + beta) % n] = x[(s + o) % n]
            if da_holds(x, r, beta, s):
                t2 += 1
                if not primitive(x): b2 += 1
            # periodic vectors with planted pattern attempt must fail
            p = rnd.choice(primes(n)); per = [rnd.randrange(3) for _ in range(n // p)]
            y = [per[i % (n // p)] for i in range(n)]
            if da_holds(y, r, beta, s): b2 += 1
    print("soundness random (n=30,60,210):", t2, "planted satisfying,", b2, "violations")
    return bad == 0 and b2 == 0

def two_spike(n, u1, u2, c, s):
    x = [c] * n; x[s % n] = u1; x[(s + n // 2) % n] = u2
    return x

def test_two_spike(nmax):
    fails = 0; checked = 0; flat_fail = []
    for n in range(12, nmax + 1, 2):
        if len(primes(n)) < 2: continue
        if not da_flat(n, 2, 1): flat_fail.append(n); continue
        for (u1, u2, c) in itertools.product(range(3), repeat=3):
            if u1 == u2: continue          # not primitive (n/2-periodic)
            for s in (0, 1, n // 3, n - 1):
                x = two_spike(n, u1, u2, c, s)
                assert primitive(x)
                checked += 1
                if not da_holds(x, 2, 1, s): fails += 1
    print("two-spike family, even n in [12,%d] with omega>=2:" % nmax, checked, "vectors,", fails,
          "not covered by DA(2,1,s); non-flat n:", flat_fail)
    return fails == 0 and not flat_fail

def ftype(n, p, i):
    d = n // p; pa = 1
    while n % (pa * p) == 0: pa *= p
    i %= n
    if i == 0: return 1
    if i % d == 0: return 2
    if i % pa == 0: return 3
    return 4

def weak_orders(k):
    out = set()
    for vals in itertools.product(range(k), repeat=k):
        # normalise to a weak order
        srt = sorted(set(vals)); out.add(tuple(srt.index(v) for v in vals))
    return sorted(out)

def test_F(nmax, betas=(1, 2, 3, 4, 5, 6, 8, 9)):
    """For even n with omega >= 3 and every p | n: is every primitive vector of F(n,p) covered by some flat DA(r,beta)?"""
    orders = weak_orders(4)
    worst = []; total = 0; unc = 0
    for n in range(30, nmax + 1, 2):
        ps = primes(n)
        if len(ps) < 3: continue
        flat = [(r, b) for r in ps for b in betas if b < n and da_flat(n, r, b)]
        for p in ps:
            for u in orders:
                x = [u[ftype(n, p, i) - 1] for i in range(n)]
                if not primitive(x): continue
                total += 1
                if not any(da_any(x, r, b) for (r, b) in flat):
                    unc += 1; worst.append((n, p, u))
    print("F(n,p), even n in [30,%d], omega>=3, all p, 75 weak orders:" % nmax, total,
          "primitive vectors,", unc, "not covered by flat DA patterns")
    for w in worst[:12]: print("   uncovered:", w)
    return unc == 0

def test_delta():
    rnd = random.Random(2); bad = 0
    for _ in range(3000):
        n = rnd.choice([6, 10, 12, 30, 42]); beta = rnd.choice([b for b in range(1, n) if __import__('math').gcd(b, n) == 1])
        p = rnd.choice(primes(n))
        if rnd.random() < 0.5:
            per = [rnd.randrange(3) for _ in range(n // p)]; x = [per[i % (n // p)] for i in range(n)]
            x[rnd.randrange(n)] += rnd.choice([0, 1])
        else:
            x = [rnd.randrange(2) for _ in range(n)]
        y = [x[i] - x[(i + beta) % n] for i in range(n)]
        px = all(x[i] == x[(i + n // p) % n] for i in range(n)); py = all(y[i] == y[(i + n // p) % n] for i in range(n))
        if px != py: bad += 1
    print("Delta_beta lemma (gcd(beta,n)=1): 3000 random tests,", bad, "violations")
    return bad == 0


# ---------------------------------------------------------------------------------------
# Proposition E: explicit offsets (k-choices of the proof) and their verification
def propE_offsets(n, p):
    """Offsets of DA(p,1,0) per the proof: first locals k_q n/q, second locals d + k'_q n/q.
    Returns (gadget points, list of local points) or None."""
    d = n // p; others = [q for q in primes(n) if q != p]
    first = {q: n // q for q in others}
    second = {q: (d + n // q) % n for q in others}
    def dist(a, b):
        t = (a - b) % n; return min(t, n - t)
    def bad(pts):
        pts = list(pts)
        return any(dist(pts[i], pts[j]) < 2 for i in range(len(pts)) for j in range(i + 1, len(pts)))
    if not bad([0, d] + list(first.values()) + list(second.values())):
        return [0, d], list(first.values()) + list(second.values())
    # repair as in the proof (only needed when n = p*q*q', omega = 3): adjust second locals of odd q,
    # and the first local of the odd prime when the other prime is 2
    for q in others:
        if q == 2: continue
        for k in range(1, q):
            second[q] = (d + k * n // q) % n
            if not any(dist(second[q], first[q2]) < 2 for q2 in others if q2 != q): break
    if 2 in others:
        for q in others:
            if q == 2: continue
            for k in range(1, q):
                first[q] = k * n // q
                if dist(first[q], second[2]) >= 2 and not any(dist(first[q], second[q2]) < 2 for q2 in others if q2 != q): break
    pts = [0, d] + list(first.values()) + list(second.values())
    return None if bad(pts) else ([0, d], list(first.values()) + list(second.values()))

def test_propE(nmax):
    """For all n <= nmax with omega >= 3 and every p | n: offsets exist, are pairwise at cyclic distance >= 2
    (so all closed arcs [o,o+1] are disjoint), and no local arc meets the coset dZ (values all equal c).
    Also checks coverage on explicit vectors for n <= 400."""
    fails = []; count = 0
    for n in range(30, nmax + 1):
        ps = primes(n)
        if len(ps) < 3: continue
        for p in ps:
            count += 1
            r = propE_offsets(n, p)
            if r is None: fails.append((n, p)); continue
            d = n // p
            for o in r[1]:
                if o % d == 0 or (o + 1) % d == 0: fails.append((n, p, 'value')); break
            if n <= 400:
                for (u1, u2, c) in [(2, 1, 0), (0, 1, 1), (1, 0, 1), (0, 2, 1), (5, 3, 4)]:
                    for s in (0, 7 % n):
                        x = [c] * n
                        for t in range(1, p): x[(s + t * d) % n] = u2
                        x[s] = u1
                        if not primitive(x): fails.append((n, p, 'notprim')); continue
                        D = lambda t: x[t % n] - x[(t + 1) % n]
                        ok = D(s) != D(s + d) and all(x[(s + o) % n] == x[(s + o + 1) % n] for o in r[1])
                        if not ok: fails.append((n, p, 'cover', u1, u2, c, s))
    print("Prop E: all n in [30,%d] with omega>=3, all p:" % nmax, count, "pairs (n,p),", len(fails), "failures", fails[:5])
    return not fails

if __name__ == "__main__":
    ok = test_delta()
    ok &= test_soundness()
    ok &= test_two_spike(int(sys.argv[1]) if len(sys.argv) > 1 else 400)
    ok &= test_propE(int(sys.argv[2]) if len(sys.argv) > 2 else 5000)
    print("ALL OK" if ok else "SOME CHECK FAILED")
