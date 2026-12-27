#!/usr/bin/env python3
"""Brute-force checks for round7/reports/ambiguity-log.md (standard library only, about 1 min).

These are sanity checks of the lemmas on small cases, not part of the proof.
 1 slice lemma                      (Lemma 1)
 2 CNF reduction                    (Lemma 2)    amb'' <= amb, same language
 3 structure of slice grammars      (Prop. 4)    rings, pairs, laminarity, amb = sum of fibres, size bounds
 4 spanning lemma, count of types   (Lemmas 5, 6)
 5 independent heavy sets           (Lemma 7)
 6 local box behaviour of one piece (Lemmas 9, 10)
 7 rank inequality                  (Lemma 11)
"""
import itertools, random, sys
from fractions import Fraction
from functools import lru_cache
from math import gcd
random.seed(7)
sys.setrecursionlimit(20000)

def rank(rows):
    rows = [[Fraction(x) for x in r] for r in rows]; rk = 0
    if not rows: return 0
    for c in range(len(rows[0])):
        p = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if p is None: continue
        rows[rk], rows[p] = rows[p], rows[rk]
        for i in range(rk+1, len(rows)):
            if rows[i][c]:
                f = rows[i][c]/rows[rk][c]
                rows[i] = [a-f*b for a, b in zip(rows[i], rows[rk])]
        rk += 1
    return rk

def solve(S, u):
    """coordinates of u in the independent list S, or None if u is not in span S"""
    d, k = len(u), len(S)
    A = [[Fraction(S[j][i]) for j in range(k)]+[Fraction(u[i])] for i in range(d)]
    r = 0
    for c in range(k):
        p = next(i for i in range(r, d) if A[i][c])
        A[r], A[p] = A[p], A[r]
        A[r] = [x/A[r][c] for x in A[r]]
        for i in range(d):
            if i != r and A[i][c]:
                f = A[i][c]; A[i] = [a-f*b for a, b in zip(A[i], A[r])]
        r += 1
    if any(A[i][k] for i in range(r, d)): return None
    return [A[i][k] for i in range(k)]

def det(A):
    A = [[Fraction(x) for x in r] for r in A]; n = len(A); D = Fraction(1)
    for c in range(n):
        p = next((i for i in range(c, n) if A[i][c]), None)
        if p is None: return 0
        if p != c: A[c], A[p] = A[p], A[c]; D = -D
        D *= A[c][c]
        for i in range(c+1, n):
            f = A[i][c]/A[c][c]
            A[i] = [a-f*b for a, b in zip(A[i], A[c])]
    return int(D)

def supp(v): return tuple(i for i, x in enumerate(v) if x)
def cross(p, q):
    if len(p) < 2 or len(q) < 2: return False
    (a, b), (c, d) = p, q
    return a < c < b < d or c < a < d < b

# ---------------------------------------------------------------- 1
def primitive(w): return (w+w).find(w, 1) == len(w)
def word(x, y): return 'a'+''.join('a'+'b'*t for t in x)+'a'+''.join('a'+'b'*t for t in y)
n1 = 0
for M, X in ((1, 6), (2, 4), (3, 3)):
    for z in itertools.product(range(1, X+1), repeat=2*M):
        assert primitive(word(z[:M], z[M:])) == (z[:M] != z[M:]); n1 += 1
print("1 slice lemma ok on", n1, "words")

# ---------------------------------------------------------------- grammars
class Gram:
    def __init__(s, start, rules):
        s.start, s.rules = start, {A: list(map(tuple, R)) for A, R in rules.items()}
        s.nul = set()
        while True:
            new = {A for A in s.rules if any(all(x in s.nul for x in r) for r in s.rules[A])}
            if new == s.nul: break
            s.nul = new
    def nt(s, x): return x in s.rules
def count_trees(g, w):
    """trees of w in an arbitrary cycle-free grammar"""
    @lru_cache(None)
    def N(A, i, j): return sum(Seq(r, i, j) for r in g.rules[A])
    @lru_cache(None)
    def Seq(r, i, j):
        if not r: return int(i == j)
        h, t = r[0], r[1:]
        if not g.nt(h): return Seq(t, i+1, j) if i < j and w[i] == h else 0
        if not t: return N(h, i, j)
        tot = 0
        for k in range(i if h in g.nul else i+1, j+1-sum(x not in g.nul for x in t)):
            s = Seq(t, k, j)
            if s: tot += s*N(h, i, k)
        return tot
    return N(g.start, 0, len(w))

def to_cnf(g):
    R = {A: [] for A in g.rules}; cnt = [0]
    def fresh(rhs):
        cnt[0] += 1; X = ('#', cnt[0]); R[X] = [rhs]; return X
    for A, rs in g.rules.items():
        for r in rs:
            if len(r) >= 2: r = tuple(x if x in g.rules else fresh((x,)) for x in r)
            R[A].append(r)
    ch = True                      # fresh right sides may still be long
    while ch:
        ch = False
        for A in list(R):
            for k, r in enumerate(R[A]):
                if len(r) > 2: R[A][k] = (r[0], fresh(r[1:])); ch = True
    nul = set()
    while True:
        new = {A for A in R if any(all(x in nul for x in r) for r in R[A])}
        if new == nul: break
        nul = new
    R2 = {}
    for A, rs in R.items():
        s = set()
        for r in rs:
            if len(r) == 1: s.add(r)
            if len(r) == 2:
                s.add(r)
                if r[0] in nul: s.add((r[1],))
                if r[1] in nul: s.add((r[0],))
        R2[A] = s
    def closure(A):
        seen, st = {A}, [A]
        while st:
            for r in R2[st.pop()]:
                if len(r) == 1 and r[0] in R2 and r[0] not in seen: seen.add(r[0]); st.append(r[0])
        return seen
    return Gram(g.start, {A: sorted({r for B in closure(A) for r in R2[B] if not (len(r) == 1 and r[0] in R2)}, key=str) for A in R2})

g0 = Gram('S', {'S': ['AB', 'BaB', 'C'], 'A': ['aA', 'a', 'D'], 'B': ['b', '', 'Bb'], 'C': ['aCb', 'ab'], 'D': ['bb', 'BDa']})
g0c = to_cnf(g0); n2 = 0
for L in range(1, 9):
    for t in itertools.product('ab', repeat=L):
        w = ''.join(t); x, y = count_trees(g0, w), count_trees(g0c, w)
        assert (x > 0) == (y > 0) and y <= x; n2 += 1
print("2 CNF reduction ok on", n2, "words")

# ---------------------------------------------------------------- 3 structure
def slice_dfa(m):
    n = 2*m; d = {(('z', 0), 'a'): ('A', 1)}
    for i in range(1, n+1):
        if i in (1, m+1): d[('A', i), 'a'] = ('A', i+1)
        else:
            d[('A', i), 'b'] = ('B', i); d[('B', i), 'b'] = ('B', i)
            if i < n: d[('B', i), 'a'] = ('A', i+1)
    return d, ('z', 0), ('B', n)

def product(g, m):
    d, s0, f = slice_dfa(m); Q = {s0} | set(d.values())
    prod = {}                                       # bottom-up productive triples
    for A, rs in g.rules.items():
        for r in rs:
            if len(r) == 1:
                for p in Q:
                    if (p, r[0]) in d: prod.setdefault((p, A, d[p, r[0]]), set()).add(r)
    ch = True
    while ch:
        ch = False; by = {}
        for (p, A, q) in list(prod): by.setdefault((p, A), []).append(q)
        for A, rs in g.rules.items():
            for r in rs:
                if len(r) == 2:
                    for p in Q:
                        for q in by.get((p, r[0]), []):
                            for t in by.get((q, r[1]), []):
                                rr = ((p, r[0], q), (q, r[1], t)); S = prod.setdefault((p, A, t), set())
                                if rr not in S: S.add(rr); ch = True
    st = (s0, g.start, f); seen, stack = {st}, [st]
    while stack:
        for r in prod.get(stack.pop(), ()):
            if len(r) == 2:
                for x in r:
                    if x not in seen: seen.add(x); stack.append(x)
    return Gram(st, {X: sorted(prod.get(X, ()), key=str) for X in seen})

def structure(g, m, X, tag):
    G = product(g, m); n = 2*m; V = list(G.rules); gsize = len(g.rules)
    succ = {A: {x for r in G.rules[A] if len(r) == 2 for x in r} for A in V}
    reach = {}
    for A in V:
        seen, st = set(), [A]
        while st:
            for y in succ[st.pop()]:
                if y not in seen: seen.add(y); st.append(y)
        reach[A] = seen
    C = {A: frozenset(B for B in reach[A] if A in reach[B]) for A in V}     # empty if trivial
    @lru_cache(None)
    def fixed(A):                                  # number of b's in the unique tree of a side child
        assert not C[A] and len(G.rules[A]) == 1
        r = G.rules[A][0]
        return 1 if len(r) == 1 else fixed(r[0])+fixed(r[1])
    step = {}
    for A in V:
        if C[A]:
            assert all((B[0], B[2]) == (A[0], A[2]) for B in C[A]) and len(C[A]) <= gsize
            ins = [(r, i) for r in G.rules[A] if len(r) == 2 for i in (0, 1) if r[i] in C[A]]
            assert len(ins) == 1                                          # ring
            (r, i), = ins
            v = [0]*(n+1); side = r[1-i]; v[side[0][1]] += fixed(side); step[A] = (r[i], tuple(v))
    def add(u, v): return tuple(a+b for a, b in zip(u, v))
    turn = {}
    for A in step:
        v, B = (0,)*(n+1), A
        while True:
            v = add(v, step[B][1]); B = step[B][0]
            if B == A: break
        assert supp(v) and set(supp(v)) <= {A[0][1], A[2][1]}; turn[A] = v
        assert sum(v) <= max(2, gsize*2**(gsize-1))
    # skeletons as (c, list of (pair, v))
    zero = (0,)*(n+1)
    @lru_cache(None)
    def exits(A):
        out = []
        for r in G.rules[A]:
            if len(r) == 1:
                v = list(zero)
                if r[0] == 'b': v[A[2][1]] += 1
                out.append((tuple(v), ()))
            elif not any(x in C[A] for x in r):
                for c1, l1 in skel(r[0]):
                    for c2, l2 in skel(r[1]): out.append((add(c1, c2), l1+l2))
        return out
    @lru_cache(None)
    def skel(A):
        if not C[A]: return exits(A)
        out, off, B = [], zero, A; pi = ((A[0][1], A[2][1]), turn[A])
        while True:
            out += [(add(off, c), (pi,)+l) for c, l in exits(B)]
            off = add(off, step[B][1]); B = step[B][0]
            if B == A: return out
    sk = skel(G.start)
    for c, l in sk:
        assert not any(cross(p, q) for (p, _), (q, _) in itertools.combinations(l, 2))
        assert sum(c) <= (2*n-1)*4*gsize*2**(2*gsize-1) and len(l) <= 2*(n+sum(c))
    var = [i for i in range(1, n+1) if i not in (1, m+1)]
    @lru_cache(None)
    def fib(u, l):
        if min(u, default=0) < 0: return 0
        if not l: return int(not any(u))
        v = l[0][1]; t = 0
        while min(u) >= 0: t += fib(u, l[1:]); u = tuple(a-b for a, b in zip(u, v))
        return t
    N = 0
    for z in itertools.product(range(1, X+1), repeat=len(var)):
        e = [0]*(n+1)
        for i, x in zip(var, z): e[i] = x
        w = word(z[:m-1], z[m-1:])
        a = count_trees(g, w); assert a == count_trees(G, w)
        assert a == sum(fib(tuple(p-q for p, q in zip(e, c)), l) for c, l in sk); N += 1
    print("3", tag, "m =", m, ":", len(sk), "skeletons, tree counts agree on", N, "words")
    return sk

def exists_grammar(m):
    """words of R_m with x_i != y_i for some i (finitely ambiguous, linked pairs, long rings)"""
    M = m-1; R = {'S': [], 'P': ['bP', 'b'], 'E': []}
    for i in range(1, M+1):
        pre = ['a']+['a', 'P']*(i-1)+['a']; mid = ['a', 'P']*(M-i)+['a']+['a', 'P']*(i-1)+['a']; post = ['a', 'P']*(M-i)
        R['S'].append(tuple(pre+[f'T{i}']+post))
        R[f'T{i}'] = [('b', f'T{i}', 'b'), ('b', 'P', f'Z{i}', 'b'), ('b', f'Z{i}', 'P', 'b')]
        R[f'Z{i}'] = [tuple(mid)]
    del R['E']
    return Gram('S', R)
structure(to_cnf(exists_grammar(2)), 2, 8, "exists i: x_i != y_i,")
structure(to_cnf(exists_grammar(3)), 3, 4, "exists i: x_i != y_i,")
# mixed grammar: composite rings, nested rings, several rings per tree, overlapping alternatives
gm = Gram('S', {'S': ['aaUaP', 'aaPaWP', 'aaPaV'], 'P': ['b', 'bP'], 'U': ['bbUb', 'bWb', 'Pa'],
                'W': ['aab', 'a', 'bWbb'], 'V': ['b', 'bV', 'aP']})
structure(to_cnf(gm), 2, 9, "mixed grammar,")

# ---------------------------------------------------------------- 4 spanning lemma, number of types
def vectors(d, kmax):
    out = []
    for i in range(d):
        for a in range(1, kmax+1): v = [0]*d; v[i] = a; out.append(tuple(v))
        for j in range(i+1, d):
            for a in range(1, kmax):
                for b in range(1, kmax-a+1): v = [0]*d; v[i] = a; v[j] = b; out.append(tuple(v))
    return out
def diag(M): return [tuple(int(k in (i, M+i)) for k in range(2*M)) for i in range(M)]
def has_W(S, M): return rank(list(S)+diag(M)) == rank(S)
vec = vectors(4, 3); W2 = diag(2); tot = hit = 0; goodS = []
def grow(S, k0):
    global tot, hit
    tot += 1
    if len(S) >= 2 and has_W(S, 2):
        hit += 1; assert len(S) >= 3; goodS.append(tuple(S))
    for k in range(k0, len(vec)):
        v = vec[k]
        if any(cross(supp(v), supp(u)) for u in S) or rank(S+[v]) <= len(S): continue
        grow(S+[v], k+1)
grow([], 0)
assert tot <= (16*3**24)**2
print("4 M=2, |v|<=3: all", tot, "independent non-crossing sets,", hit, "span W, all of rank >= 3")
h3 = 0
for _ in range(60000):
    M = 3; S = []; j = random.randrange(M)
    for _ in range(12):
        i, k = random.randrange(6), random.randrange(6)
        if not S and random.random() < .8: i, k = j, j+3
        v = [0]*6; v[i] = random.randint(1, 2)
        if k != i: v[k] = v[i] if random.random() < .7 else random.randint(1, 2)
        v = tuple(v)
        if any(cross(supp(v), supp(u)) for u in S) or rank(S+[v]) <= len(S): continue
        S.append(v)
        if has_W(S, 3): h3 += 1; assert len(S) >= 5; break
print("4 M=3 random:", h3, "minimal spanning sets, all of rank >= 5")

# ---------------------------------------------------------------- 5 independent heavy sets
def circuits_max(V):
    best = 1; d = len(V[0])
    for k in range(2, len(V)+1):
        for T in itertools.combinations(range(len(V)), k):
            sub = [V[i] for i in T]
            if rank(sub) == k-1 and all(rank(sub[:i]+sub[i+1:]) == k-1 for i in range(k)):
                r = solve(sub[:-1], sub[-1]); L = 1
                for x in r: L = L*x.denominator//gcd(L, x.denominator)
                best = max([best, L]+[abs(int(x*L)) for x in r])
    return best
n5 = 0
for _ in range(60):
    V = [tuple(random.choice(vectors(3, 3))) for _ in range(4)]
    kap = circuits_max(V); fibres = {}
    for q in itertools.product(range(0, 3*kap+4), repeat=4):
        z = tuple(sum(a*v[i] for a, v in zip(q, V)) for i in range(3))
        if max(z) <= 3*kap+3: fibres.setdefault(z, []).append(q)
    for z, qs in fibres.items():
        assert any(rank([v for a, v in zip(q, V) if a >= kap]) == sum(a >= kap for a in q) for q in qs); n5 += 1
print("5 independent heavy representation found for", n5, "points")

# ---------------------------------------------------------------- 6 + 7 one piece on the box
def rank_mod(A, p=2**31-1):
    A = [[x % p for x in r] for r in A]; rk = 0
    for c in range(len(A[0])):
        q = next((i for i in range(rk, len(A)) if A[i][c]), None)
        if q is None: continue
        A[rk], A[q] = A[q], A[rk]; inv = pow(A[rk][c], -1, p)
        for i in range(rk+1, len(A)):
            if A[i][c]:
                f = A[i][c]*inv % p; A[i] = [(a-f*b) % p for a, b in zip(A[i], A[rk])]
        rk += 1
    return rk
n6 = vstar = 0; M = 2; B = 5; box = list(itertools.product(range(B), repeat=M))
random.shuffle(goodS)
for S in goodS[:600]:
    coW = [solve(S, w) for w in W2]
    S1 = [v for i, v in enumerate(S) if any(c[i] for c in coW)]
    assert has_W(S1, M) and len(S1) >= 3
    while True:                                                 # generic base point with all n_v(D) >= 0
        om = [random.randrange(1, 10**7) for _ in range(M)]
        nD = [om[0]*coW[0][i]+om[1]*coW[1][i] for i in range(len(S))]
        if any(v in S1 and x < 0 for v, x in zip(S, nD)):
            if random.random() < .02: break
            continue
        if all(x > 10**4 for v, x in zip(S, nD) if v in S1): break
    if any(v in S1 and x <= 10**4 for v, x in zip(S, nD)): continue
    # offset: subtract an integral combination so that D - c' is close to the cone of S
    q = [int(x)-50 if v in S1 else random.randint(-1, 1) for v, x in zip(S, nD)]
    D = om+om; c = [D[i]-sum(a*v[i] for a, v in zip(q, S))+random.randint(0, 1) for i in range(4)]
    F = []
    for h in box:
        row = []
        for e in box:
            z = [om[0]+h[0], om[1]+h[1], om[0]+e[0], om[1]+e[1]]
            r = solve(S, [a-b for a, b in zip(z, c)])
            row.append(int(r is not None and all(x.denominator == 1 and x >= 0 for x in r)))
        F.append(row)
    cols = len({tuple(col) for col in zip(*F)})
    mins = [abs(det([[v[i] for i in J] for v in S1])) for J in itertools.combinations(range(4), len(S1))]
    tau = 0
    for x in mins: tau = gcd(tau, x)
    if len(S1) == 4: bound = tau
    else:
        nu = [x//tau for x in mins]                             # |nu| in reverse coordinate order
        bound = tau*(1+(B-1)*(nu[0]+nu[1]))
    assert rank_mod(F) <= cols <= bound; n6 += any(map(any, F)); vstar += len(S1) < len(S) and any(map(any, F))
print("6 M=2 box: rank <= distinct columns <= #classes for all sampled pieces;", n6, "nonempty,", vstar, "with an extra v*")
for M, B in ((1, 9), (2, 4), (3, 3)):
    box = list(itertools.product(range(B), repeat=M))
    F = [[sum(a != b for a, b in zip(h, e)) for e in box] for h in box]
    p = max(map(max, F)); r = rank_mod(F); assert B**M <= (1+r)**p
    print(f"7 'exists i' cover M={M} B={B}: ply {p}, rank F = {r}, B^M = {B**M} <= (1+r)^p = {(1+r)**p}")
print("ALL CHECKS PASSED")
