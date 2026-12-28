#!/usr/bin/env python3
"""Check of Lemma S (stretch insertion) for arbitrary CNF grammars (stdlib only).

Lemma S: let X =>* f Y f' be a spine stretch of a derivation S =>* P X P', Y =>* M of
z = P f M f' P'. Let a = C(f,f') = {(X,Y): X =>* f Y f'}, gf and f'h the rotations of z
fixed by the stretch, b = C(g,h). If (ab)^w R a in the monoid of Boolean matrices (exists x with
(ab)^w x = a, (ab)^w the idempotent power), then z^(2N+1) is in L(G) for every N that is a multiple of the period of ab and
at least its index.
The script draws random CNF grammars, random accepted words z, all stretches (i,i',j',j),
tests the hypothesis in the full Boolean matrix monoid, and verifies the conclusion by CYK.
Usage: python3 check_stretch-insert_A.py [trials] [seed]. Runtime: ~1-2 min for 300 trials.
"""
import random, sys, itertools

def rand_grammar(rng, g):
    bins = {}
    for A in range(g):
        for _ in range(rng.randint(1, 4)):
            bins.setdefault(A, set()).add((rng.randrange(g), rng.randrange(g)))
    term = {A: set(c for c in 'ab' if rng.random() < 0.5) for A in range(g)}
    return bins, term

def cyk(G, g, s, hole=None):
    """table[i][l] = set of nonterminals deriving s[i:i+l]; '#' is the hole, derived only by `hole`."""
    bins, term = G
    n = len(s)
    T = [[set() for _ in range(n + 1)] for _ in range(n + 1)]
    for i, c in enumerate(s):
        T[i][1] = {hole} if c == '#' else {A for A in range(g) if c in term[A]}
    for l in range(2, n + 1):
        for i in range(n - l + 1):
            S = set()
            for k in range(1, l):
                L, R = T[i][k], T[i + k][l - k]
                if not L or not R:
                    continue
                for A in range(g):
                    if A in S:
                        continue
                    for (B, C) in bins.get(A, ()):
                        if B in L and C in R:
                            S.add(A); break
            T[i][l] = S
    return T

def derives(G, g, A, s):
    if not s:
        return False
    return A in cyk(G, g, s)[0][len(s)]

def context(G, g, f, f2):
    """C(f,f2) as a frozenset of pairs (X,Y): X =>* f Y f2 (identity on the empty context)."""
    if not f and not f2:
        return frozenset((X, X) for X in range(g))
    rel = set()
    for Y in range(g):
        s = f + '#' + f2
        T = cyk(G, g, s, hole=Y)
        for X in T[0][len(s)]:
            rel.add((X, Y))
    return frozenset(rel)

def mul(a, b):
    return frozenset((x, z) for (x, y) in a for (y2, z) in b if y == y2)

def R_stable(a, ab, g):
    """exists Boolean matrix x with ab x = a: take the largest x = {(y,z): row-wise residual}."""
    # largest x with ab x <= a: x(y,z)=1 iff for all w: ab(w,y) -> a(w,z)
    x = frozenset((y, z) for y in range(g) for z in range(g)
                  if all(((w, z) in a) for (w, yy) in ab if yy == y))
    return mul(ab, x) == a

def omega_N(e, g):
    seen = {}
    p = frozenset((X, X) for X in range(g)); k = 0
    while p not in seen:
        seen[p] = k; p = mul(p, e); k += 1
    idx, per = seen[p], k - seen[p]
    N = per
    while N < max(idx, 1):
        N += per
    return N

def main():
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    hyp = conc = viol = naive_fail = 0
    for t in range(trials):
        g = rng.randint(2, 4)
        G = rand_grammar(rng, g)
        n = rng.randint(3, 7)
        z = ''.join(rng.choice('ab') for _ in range(n))
        if not derives(G, g, 0, z):
            continue
        for i in range(n + 1):          # f = z[i:i1], M = z[i1:j1], f' = z[j1:j]
            for i1 in range(i, n + 1):
                for j1 in range(i1 + 1, n + 1):
                    for j in range(j1, n + 1):
                        P, f, M, f2, P2 = z[:i], z[i:i1], z[i1:j1], z[j1:j], z[j:]
                        if not f and not f2:
                            continue
                        U = context(G, g, P, P2)
                        a = context(G, g, f, f2)
                        Ys = {Y for Y in range(g) if derives(G, g, Y, M)}
                        pairs = [(X, Y) for (X, Y) in a if (0, X) in U and Y in Ys]
                        if not pairs:
                            continue
                        gg = z[i1:] + z[:i]       # gf = rotation of z
                        hh = z[j:] + z[:j1]       # f'h = rotation of z
                        b = context(G, g, gg, hh)
                        ab = mul(a, b)
                        N = omega_N(ab, g)
                        e = ab
                        for _ in range(N - 1):
                            e = mul(e, ab)
                        naive = R_stable(a, ab, g)          # a R ab (insufficient, see report)
                        strong = R_stable(a, e, g)          # a R (ab)^w (the correct hypothesis)
                        w = z * (2 * N + 1)
                        ok = derives(G, g, 0, w) if len(w) <= 60 else None
                        if naive and not strong and ok is False:
                            naive_fail += 1
                        if not strong:
                            continue
                        hyp += 1
                        if ok is None:
                            continue
                        conc += 1
                        if not ok:
                            viol += 1
                            print("VIOLATION", G, z, (i, i1, j1, j), N)
    print(f"stretches with a R (ab)^w: {hyp}; conclusion tested: {conc}; violations: {viol}")
    print(f"stretches with a R ab but not a R (ab)^w and z^(2N+1) rejected: {naive_fail}")

if __name__ == '__main__':
    main()
