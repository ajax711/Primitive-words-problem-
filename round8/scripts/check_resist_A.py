#!/usr/bin/env python3
"""Round 8, agent A, wave 3: single-anchor resistance search (route A8-2). Standard library.
Usage: python3 check_resist_A.py n trials t terms [seed]. Random sums of lattice indicators; a vector is
"resistant" if no single anchor/difference anchor (beta among 1..6 and divisors of n) plus at most t
direct chords certifies it, laminarity ignored (so resistance is robust, coverage is optimistic)."""
import sys, random, itertools
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_diffanchor_A import primes, primitive

def divisors(n): return [d for d in range(1, n+1) if n % d == 0]

def betaset(n):
    B = set(range(1, 7))
    for d in divisors(n):
        if d < n and d <= n // 2: B.add(d)
    return sorted(B)

def cert_C1(x, t, B):
    """single-anchor certificates ignoring laminarity. returns (type, beta, s, E) or None.
    plain anchor: sign(D(s)) = sg != 0; prime q covered if some k in 1..q-1 has sign(D(s+k n/q)) != sg.
    DA: D(s) != D(s+d_r); prime q != r covered if some k,k' with D(s+k n/q)=0 and D(s+d_r+k' n/q)=0.
    uncovered primes E (|E| <= t) need a direct chord: some i with x_i != x_{i+n/q}."""
    n = len(x); ps = primes(n)
    direct_ok = {q: any(x[i] != x[(i + n//q) % n] for i in range(n)) for q in ps}
    for beta in B:
        D = [x[i] - x[(i + beta) % n] for i in range(n)]
        sgn = [(v > 0) - (v < 0) for v in D]
        for s in range(n):
            if sgn[s] != 0:
                E = [q for q in ps if not any(sgn[(s + k*(n//q)) % n] != sgn[s] for k in range(1, q))]
                if len(E) <= t and all(direct_ok[q] for q in E): return ('anchor', beta, s, E)
            for r in ps:
                d = n // r
                if D[s] == D[(s + d) % n]: continue
                E = []
                for q in ps:
                    if q == r: continue
                    a = any(D[(s + k*(n//q)) % n] == 0 for k in range(1, q))
                    b = any(D[(s + d + k*(n//q)) % n] == 0 for k in range(1, q))
                    if not (a and b): E.append(q)
                if len(E) <= t and all(direct_ok[q] for q in E): return ('DA', beta, s, r, E)
    return None

def lattice_vec(n, terms, rnd):
    x = [0]*n
    divs = [d for d in divisors(n) if 1 < d < n]
    for _ in range(terms):
        m = rnd.choice(divs); a = rnd.randrange(m); c = rnd.choice([1, 1, 2, -1])
        for i in range(a, n, m): x[i] += c
    mn = min(x); return [v - mn for v in x]

if __name__ == "__main__":
    n = int(sys.argv[1]); trials = int(sys.argv[2]); t = int(sys.argv[3]); terms = int(sys.argv[4])
    rnd = random.Random(int(sys.argv[5]) if len(sys.argv) > 5 else 0)
    B = betaset(n); found = 0; tot = 0
    for _ in range(trials):
        x = lattice_vec(n, terms, rnd)
        if not primitive(x): continue
        tot += 1
        if cert_C1(x, t, B) is None:
            found += 1
            supp = {}
            print("RESISTANT:", n, "t =", t, x if n <= 60 else "")
            if found >= 5: break
    print(n, "primitive tested:", tot, "resistant:", found)
