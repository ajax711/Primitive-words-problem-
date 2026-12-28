#!/usr/bin/env python3
"""Round 8, agent A, wave 4: test of Conjecture W (route A8-6). Standard library.
Certificate class W(t): ONE plain anchor (s, beta, sign) with partner arcs (s+k n/q, beta), k in 1..q-1, OR one
difference anchor DA(r, beta, s) with zero-locals at s+k n/q and s+d+k' n/q; every prime not covered gets a direct
chord x_i != x_{i+n/q}; such primes must lie among the t smallest primes of n. All arcs laminar (closed arcs
pairwise disjoint or strictly nested, cut at a point inside no arc). beta ranges over 1..4 and the prime powers
dividing n. A W(t)-certificate for every primitive x would give O(1) position-indexed width (Spine Lemma+ with
O(1) fixed-prime direct chords). Usage: python3 check_conjW_A.py n trials seed  (n=210: about 1 min)."""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_diffanchor_A import primes, primitive

def laminar(arcs, n):
    cover = [0] * n
    for (a, L) in arcs:
        for t in range(1, L + 1): cover[(a + t) % n] += 1
    cuts = [c for c in range(n) if cover[c] == 0]
    if not cuts: return False
    c = cuts[0]
    iv = sorted(((a - c) % n, (a - c) % n + L) for (a, L) in arcs)
    used = set()
    for (l, r) in iv:
        if l in used or r in used: return False
        used.add(l); used.add(r)
    for i in range(len(iv)):
        for j in range(i + 1, len(iv)):
            (l1, r1), (l2, r2) = iv[i], iv[j]
            if l1 < l2 < r1 < r2: return False
    return True

def finish(x, arcs, rest, allowed):
    n = len(x)
    for q in rest:
        if q not in allowed: return False
        ok = False
        for i in range(n):
            if x[i] != x[(i + n // q) % n] and laminar(arcs + [(i, n // q)], n):
                arcs = arcs + [(i, n // q)]; ok = True; break
        if not ok: return False
    return True

def certW(x, t):
    n = len(x); ps = primes(n); allowed = set(ps[:t])
    betas = set(range(1, 5))
    for p in ps:
        q = p
        while n % q == 0 and q < n:
            betas.add(q); q *= p
    for beta in sorted(b for b in betas if b < n):
        D = [x[i] - x[(i + beta) % n] for i in range(n)]
        sg = [(v > 0) - (v < 0) for v in D]
        for s in range(n):
            if sg[s] != 0:                          # plain anchor
                arcs = [(s, beta)]; rest = []
                for q in ps:
                    got = False
                    for k in range(1, q):
                        o = (s + k * (n // q)) % n
                        if sg[o] != sg[s] and laminar(arcs + [(o, beta)], n):
                            arcs.append((o, beta)); got = True; break
                    if not got: rest.append(q)
                if finish(x, arcs, rest, allowed): return ('anchor', beta, s)
            for r in ps:                            # difference anchor
                d = n // r
                if D[s] == D[(s + d) % n] or d <= beta: continue
                arcs = [(s, d + beta), ((s + beta) % n, d - beta)]; rest = []
                for q in ps:
                    if q == r: continue
                    got = False
                    for k in range(1, q):
                        o = (s + k * (n // q)) % n
                        if D[o] != 0 or not laminar(arcs + [(o, beta)], n): continue
                        for k2 in range(1, q):
                            o2 = (s + d + k2 * (n // q)) % n
                            if D[o2] == 0 and laminar(arcs + [(o, beta), (o2, beta)], n):
                                arcs += [(o, beta), (o2, beta)]; got = True; break
                        if got: break
                    if not got: rest.append(q)
                if finish(x, arcs, rest, allowed): return ('DA', beta, s, r)
    return None

def fams(n, rnd):
    ps = primes(n)
    divs = [m for m in range(2, n) if n % m == 0]
    kind = rnd.choice(['lattice', 'lattice', 'spikes', 'Fnp', 'rough'])
    if kind == 'lattice':
        x = [0] * n
        for _ in range(rnd.choice([2, 3, 4])):
            m = rnd.choice(divs); a = rnd.randrange(m); c = rnd.choice([1, 2, -1])
            for i in range(a, n, m): x[i] += c
    elif kind == 'spikes':
        x = [1] * n
        for _ in range(rnd.choice([1, 2, 3])): x[rnd.randrange(n)] = rnd.choice([0, 2, 3])
    elif kind == 'Fnp':
        p = rnd.choice(ps); d = n // p; pa = 1
        while n % (pa * p) == 0: pa *= p
        u = [rnd.randrange(3) for _ in range(4)]; s = rnd.randrange(n)
        x = [0] * n
        for i in range(n):
            j = (i - s) % n
            x[i] = u[0] if j == 0 else u[1] if j % d == 0 else u[2] if j % pa == 0 else u[3]
    else:
        x = [rnd.randrange(2) for _ in range(n)]
    mn = min(x); return kind, [v - mn for v in x]

if __name__ == "__main__":
    n = int(sys.argv[1]); trials = int(sys.argv[2]); rnd = random.Random(int(sys.argv[3]))
    from collections import Counter
    tot = Counter(); fail = Counter(); ex = []
    for _ in range(trials):
        kind, x = fams(n, rnd)
        if not primitive(x): continue
        tot[kind] += 1
        for t in (0, 1, 2):
            if certW(x, t) is not None: break
        else:
            fail[kind] += 1; ex.append(x)
            continue
        if t > 0: fail[(kind, 'needs t=%d' % t)] += 1
    print("n =", n, "tested:", dict(tot)); print("W(2) failures / t needed:", dict(fail))
    for x in ex[:3]: print("  W(2)-uncovered:", x if n <= 70 else "(long)")
