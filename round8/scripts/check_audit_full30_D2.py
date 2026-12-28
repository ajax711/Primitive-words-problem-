"""Independent brute-force test of the cover claimed in infinite-ambiguity/round6/reports/full30.md
(Q ∩ D^30, D = a(ab+)+). Each test of full30 is implemented as the language membership it defines:
 T1: some axis c gives a primitive 30-bit sample v_j = w[c - B_j]  (reflected-columns §1, fixed-m column test),
     or the length tuple is invariant under none of the shifts 15, 10, 6 (all-counts piece);
 T2: disjoint triple (three pairwise non-crossing unequal pairs, one per direction, 6 distinct endpoints), or
     shared test (u,p),(u,q) in two directions, q strictly before p clockwise from u, lcp(u,p)+lcs(u,q) < L_u,
     plus an unequal third pair of the remaining direction inside one of the three arcs cut by u, q, p;
 T3: for u and (a,b) in {(10,15),(15,20)}: q=u+a, p=u+b, lcp(u,p)+lcs(u,q) < L_u and
     (lcp(q,q-6)+lcs(u,q) < L_q or lcp(u,p)+lcs(p,p+6) < L_p).
Every primitive tuple must pass some test (coverage); every passing tuple must be primitive (soundness).
Usage: python3 check_audit_full30_D2.py N SEED   (stdlib)"""
import random, sys, itertools
n = 30
DIRS = (15, 10, 6)
PAIRS = [[(i, j) for i in range(n) for j in range(i + 1, n) if (j - i) % d == 0] for d in DIRS]

def primitive(w): return (w + w).find(w, 1) == len(w)
def lcp(x, y):
    k = 0
    while k < len(x) and k < len(y) and x[k] == y[k]: k += 1
    return k
def lcs(x, y): return lcp(x[::-1], y[::-1])
def inside(a, b, x):  # x strictly inside clockwise arc (a, b)
    return 0 < (x - a) % n < (b - a) % n
def noncross(e, f):
    (a, b), (c, d) = e, f
    if len({a, b, c, d}) < 4: return False
    return inside(a, b, c) == inside(a, b, d)

def t1(z):
    L = [len(s) for s in z]
    if all(any(L[i] != L[(i + d) % n] for i in range(n)) for d in DIRS): return 'C0'
    w = ''.join(z); N = len(w); B = []; pos = 0
    for s in z: B.append(pos); pos += len(s)
    for c in range(N):
        v = ''.join(w[(c - b) % N] for b in B)
        if primitive(v): return 'axis'
    return None

def t2(z, U):
    for e in U[0]:
        for f in U[1]:
            if not noncross(e, f): continue
            for g in U[2]:
                if noncross(e, g) and noncross(f, g): return 'triple'
    L = [len(s) for s in z]
    for A, Bd in itertools.permutations(range(3), 2):
        C = 3 - A - Bd
        for u in range(n):
            for p in [(u + k * DIRS[A]) % n for k in range(1, n // DIRS[A])]:
                for q in [(u + k * DIRS[Bd]) % n for k in range(1, n // DIRS[Bd])]:
                    if not ((q - u) % n < (p - u) % n): continue
                    if lcp(z[u], z[p]) + lcs(z[u], z[q]) >= L[u]: continue
                    for (i, j) in U[C]:
                        if len({u, p, q, i, j}) < 5: continue
                        arcs = [(u, q), (q, p), (p, u)]
                        if any(inside(a, b, i) and inside(a, b, j) for a, b in arcs): return 'shared'
    return None

def t3(z):
    L = [len(s) for s in z]
    for u in range(n):
        for a, b in ((10, 15), (15, 20)):
            q, p = (u + a) % n, (u + b) % n
            if lcp(z[u], z[p]) + lcs(z[u], z[q]) >= L[u]: continue
            if lcp(z[q], z[(q - 6) % n]) + lcs(z[u], z[q]) < L[q]: return 't3q'
            if lcp(z[u], z[p]) + lcs(z[p], z[(p + 6) % n]) < L[p]: return 't3p'
    return None

def cover(z):
    U = [[(i, j) for (i, j) in P if z[i] != z[j]] for P in PAIRS]
    return t2(z, U) or t3(z) or t1(z)

def segs(maxlen):
    out = []
    for Lg in range(3, maxlen + 1):
        for t in itertools.product('ab', repeat=Lg - 2):
            s = 'aa' + ''.join(t)
            if 'aa' not in s[1:] and s[-1] == 'b': out.append(s)
    return out

def gen(rng, pool):
    kind = rng.random()
    if kind < 0.5:  # proof's critical shape: residues 1..4 mod 5 background, six active sections at multiples of 5
        bg = [rng.choice(pool) for _ in range(5)]
        if rng.random() < 0.5: bg = [bg[1]] * 5
        z = [bg[i % 5] for i in range(n)]
        act = rng.choice([2, 3, 4])
        sub = rng.sample(pool, act)
        for i in range(0, n, 5): z[i] = rng.choice(sub)
        for _ in range(rng.choice([0, 0, 1])): z[rng.randrange(n)] = rng.choice(pool)
    else:
        per = rng.choice([1, 2, 3, 5, 6, 10, 15])
        sub = rng.sample(pool, rng.choice([2, 3]))
        base = [rng.choice(sub) for _ in range(per)]
        z = [base[i % per] for i in range(n)]
        for _ in range(rng.choice([1, 2, 3, 4])): z[rng.randrange(n)] = rng.choice(sub)
    return tuple(z)

def main(N, seed):
    rng = random.Random(seed)
    pools = [segs(5), segs(6), ['aabab', 'aabbb', 'aababb', 'aabbab', 'aabbbb', 'aabb', 'aab']]
    prim = miss = unsound = 0; kinds = {}
    for it in range(N):
        z = gen(rng, rng.choice(pools))
        w = ''.join(z); pr = primitive(w)
        cv = cover(z)
        if cv and not pr: unsound += 1; print('UNSOUND', z, cv)
        if pr:
            prim += 1
            kinds[cv] = kinds.get(cv, 0) + 1
            if not cv:
                miss += 1
                if miss <= 5: print('MISS', z, flush=True)
    print(f'samples={N} primitive={prim} misses={miss} unsound={unsound} by-test={kinds}')

A = sys.argv[1:] + [None] * 2
main(int(A[0] or 2000), int(A[1] or 1))
