#!/usr/bin/env python3
"""Checks for round7/reports/size-A.md (Agent A, wave 4). Standard library only. Runtime: about 1-2 minutes.

Gap vectors x in N^n stand for words a b^{x_0} ... a b^{x_{n-1}}.
DC certificate: one chord {i,k} (i<k gap indices) per prime p | n with k-i = 0 mod n/p and x_i != x_k,
chords pairwise vertex-disjoint and non-crossing.

T1  interval DP (mirrors the grammar of Theorem 1) agrees with direct backtracking search.
T2  soundness: every certificate found excludes every period (brute-force period check).
T3  DCW coverage, odd n, exhaustive over W_n vectors with small entries.
T4  DCW coverage, odd n, random and sub-box adversarial W_n vectors.
T5  even n: W_12 vectors with entries < 4 that have no DC certificate (observed 480 of 14160 primitive ones
    fail; the first one is printed); n = 6 has no DC certificate at all for W-vectors.
T6  outside W_n, DC certificates can fail (spike example), which is why the outside-W grammar is needed.
T7  density lemma (size-A.md §9): for x in W_n not invariant under n/p, every D_p cyclically consecutive positions
    contain i with x_i != x_{i+n/p}, D_p = #{k mod n : some prime q != p, q | n, divides k}.
T8  greedy side-by-side certificate of Theorem 5 on random W-vectors for n with omega(n)*sum(1/p) + omega(n)/n <= 1.
"""
import itertools, random, sys
from functools import lru_cache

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

def primitive(x):
    n = len(x)
    return all(any(x[i] != x[(i + n // p) % n] for i in range(n)) for p in primes(n))

def f_vector(n):
    f = [0] * n
    ps = primes(n)
    for T in itertools.product([0, 1], repeat=len(ps)):
        pos = sum(n // p for p, t in zip(ps, T) if t) % n
        f[pos] += (-1) ** sum(T)
    return f

def inW(x):
    n = len(x); f = f_vector(n)
    return all(sum(f[(i - j) % n] * x[i] for i in range(n)) == 0 for j in range(n))

def crosses(c1, c2):
    a, b = c1; c, d = c2
    return (a < c < b < d) or (c < a < d < b)

def ok(c1, c2):
    return not (set(c1) & set(c2)) and not crosses(c1, c2)

def chords(x, p):
    n = len(x); d = n // p
    return [(i, k) for i in range(n) for k in range(i + d, n, d) if x[i] != x[k]]

def search(x):
    """backtracking search for a DC certificate; returns list of chords or None"""
    ps = primes(len(x))
    opts = sorted((chords(x, p) for p in ps), key=len)
    def rec(t, chosen):
        if t == len(opts):
            return chosen
        for c in opts[t]:
            if all(ok(c, u) for u in chosen):
                r = rec(t + 1, chosen + [c])
                if r is not None:
                    return r
        return None
    return rec(0, [])

def dp(x):
    """interval DP: A(i,j) = set of frozensets S of primes certifiable by a laminar disjoint chord family inside
    gaps i..j-1, each chord credited to one prime.  This is the nonterminal set A[i,j,S] of Theorem 1."""
    n = len(x); ps = primes(n)
    @lru_cache(maxsize=None)
    def A(i, j):
        if i >= j:
            return frozenset([frozenset()])
        res = set(A(i + 1, j))                      # gap i free
        for k in range(i + 1, j):                   # chord {i,k}
            if x[i] == x[k]:
                continue
            for p in ps:
                if (k - i) % (n // p):
                    continue
                for S1 in A(i + 1, k):
                    if p in S1:
                        continue
                    for S2 in A(k + 1, j):
                        if S2 & S1 or p in S2:
                            continue
                        res.add(S1 | S2 | {p})
        return frozenset(res)
    return frozenset(ps) in A(0, n)

def W_vectors(n, k):
    """all x in W_n with 0 <= x_i < k, as sums of d_p-periodic components (first component carries the base)"""
    ps = primes(n); seen = set()
    def comps(idx):
        d = n // ps[idx]; lo = -(k - 1) if idx > 0 else 0
        for c0 in ([0] if idx > 0 else range(k)):
            for rest in itertools.product(range(lo, k), repeat=d - 1):
                yield (c0,) + rest
    pools = [list(comps(i)) for i in range(len(ps))]
    for combo in itertools.product(*pools):
        x = tuple(sum(c[i % len(c)] for c in combo) for i in range(n))
        if min(x) < 0 or max(x) >= k or x in seen:
            continue
        seen.add(x)
        yield x

def periods_ok(x, cert):
    n = len(x)
    for (i, k) in cert:
        if x[i] == x[k]:
            return False
    return True

def main():
    rnd = random.Random(2026)
    # T1 + T2
    agree = tot = 0
    for n in (15, 21, 12, 30):
        for _ in range(300 if n < 30 else 60):
            ps = primes(n)
            comps = [[rnd.randrange(3) for _ in range(n // p)] for p in ps]
            x = tuple(sum(c[i % len(c)] for c in comps) for i in range(n))
            if rnd.random() < 0.3:
                x = tuple(v + (1 if i == rnd.randrange(n) else 0) for i, v in enumerate(x))
            if not primitive(x):
                continue
            tot += 1
            s = search(x); d = dp(x)
            agree += ((s is not None) == d)
            if s is not None:
                assert periods_ok(x, s) and primitive(x)
    print("T1/T2 DP == search, certificates sound:", agree, "of", tot)
    # T3
    for n, k in ((15, 6), (21, 4), (33, 3)):
        t = b = 0; ex = None
        for x in W_vectors(n, k):
            if primitive(x):
                t += 1
                if search(x) is None:
                    b += 1; ex = x
        print("T3 W-exhaustive n=%d entries<%d: primitive %d, no DC certificate %d" % (n, k, t, b), ex or "")
    # T4
    for n, T in ((105, 300), (1155, 25), (45, 500), (225, 60)):
        ps = primes(n); t = b = 0
        for r in range(T):
            x = [0] * n
            if r % 2 == 0:
                for p in ps:
                    c = [rnd.randrange(3) for _ in range(n // p)]
                    for i in range(n):
                        x[i] += c[i % len(c)]
            else:
                for q in ps:
                    others = [p for p in ps if p != q]
                    if not others:
                        continue
                    fix = {p: rnd.randrange(p) for p in rnd.sample(others, rnd.randint(1, len(others)))}
                    w = rnd.choice([1, -1, 2])
                    for i in range(n):
                        if all(i % p == v for p, v in fix.items()):
                            x[i] += w
            m = min(x); x = tuple(v - m for v in x)
            if primitive(x):
                t += 1
                if search(x) is None:
                    b += 1
        print("T4 random/sub-box W n=%d: primitive %d, no DC certificate %d" % (n, t, b))
    # T5
    t = b = 0; ex = None
    for x in W_vectors(12, 4):
        if primitive(x):
            t += 1
            if search(x) is None:
                b += 1; ex = ex or x
    print("T5 W-exhaustive n=12 entries<4: primitive %d, no DC certificate %d, first %s, inW %s"
          % (t, b, ex, inW(ex)))
    t = b = 0
    for x in W_vectors(6, 4):
        if primitive(x):
            t += 1; b += search(x) is None
    print("T5 n=6 W-vectors entries<4: primitive %d, no DC certificate %d" % (t, b))
    # T6
    x = tuple([1] * 9 + [2] + [1] * 5)
    print("T6 spike n=15:", x, "primitive", primitive(x), "inW", inW(x), "DC certificate", search(x))
    extra(rnd)

def D_p(n, p):
    qs = [q for q in primes(n) if q != p]
    return sum(1 for k in range(n) if any(k % q == 0 for q in qs))

def greedy(x):
    """Theorem 5 construction: consecutive disjoint side arcs [i, i+n/p], each start the first point of E_p
    after the previous arc.  Returns the chords or None."""
    n = len(x); pos = 0; out = []
    for p in primes(n):
        d = n // p; i = pos
        while i + d < n and x[i] == x[i + d]:
            i += 1
        if i + d >= n:
            return None
        out.append((i, i + d)); pos = i + d + 1
    return out

def random_W(n, rnd, k=3):
    x = [0] * n
    for p in primes(n):
        if rnd.random() < 0.8:
            c = [rnd.randrange(k) for _ in range(n // p)]
            for i in range(n):
                x[i] += c[i % len(c)]
    m = min(x)
    return tuple(v - m for v in x)

def extra(rnd):
    # T7
    worst = {}
    for n in (105, 1155, 225, 45, 385):
        for _ in range(40 if n < 1000 else 8):
            x = random_W(n, rnd, 2)
            for p in primes(n):
                E = [i for i in range(n) if x[i] != x[(i + n // p) % n]]
                if not E:
                    continue
                D = D_p(n, p)
                gaps = [((E[(t + 1) % len(E)] - E[t]) % n) or n for t in range(len(E))]
                g = max(gaps) - 1          # longest run of cyclically consecutive non-E positions
                assert g < D, (n, p, g, D)
                worst[n] = max(worst.get(n, 0), g / D)
    print("T7 density lemma: longest E_p-free run / D_p, worst per n:", {k: round(v, 3) for k, v in worst.items()})
    # T8
    for n in (23 * 29, 31 * 37 * 41, 23 * 23 * 29):
        ps = primes(n); r = len(ps)
        cond = r * sum(1 / p for p in ps) + r / n
        good = 0; T = 20
        for _ in range(T):
            x = random_W(n, rnd)
            if not primitive(x):
                continue
            c = greedy(x)
            assert c is not None
            assert all(ok(a, b) for a in c for b in c if a != b)
            assert all(x[i] != x[k] and (k - i) % (n // p) == 0 for (i, k), p in zip(c, ps))
            good += 1
        print("T8 n=%d primes %s condition %.3f <= 1: greedy certificate valid on %d primitive W-vectors"
              % (n, ps, cond, good))

if __name__ == "__main__":
    main()
