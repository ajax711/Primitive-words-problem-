#!/usr/bin/env python3
"""Audit (agent B) of D's repairs in round7/reports/audit-labels-A.md, secs. 1, 2, 4. Stdlib only.
Written without opening D's check script beyond its header.
 T1  outside W_n: x notin W_n  <=>  some j has <sigma^j f, x> != 0, f = prod_p (1 - sigma^{n/p}) e_0;
     support of f has 2^omega(n) distinct points with coefficients +-1.
 T2  the per-j signed-sum language: literal CFG (one per j, shared Free) built and parsed (Earley) against
     brute force "gap vector not in W_n", n = 4, 6; rule counts reported.
 T3  Spine Lemma: literal position-indexed grammar built from the text, parsed (Earley) on all gap vectors
     with small entries, against brute force L(Pi); as written (no re-anchor, sign c) and repaired.
 T4  Proposition L' arithmetic for all odd n <= LIMIT with omega >= 3 and every p; full sign/flatness check
     of the 8 patterns on all 70 primitive order types for several n.
Runtime: about 1-3 minutes."""
import sys, os, random, itertools
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cfg import Parser, word_of, size
rnd = random.Random(2026)

def fac(n):
    f = {}; q = 2
    while q * q <= n:
        while n % q == 0: f[q] = f.get(q, 0) + 1; n //= q
        q += 1
    if n > 1: f[n] = 1
    return f

# ---------------- T1
def fvec(n):
    ps = list(fac(n)); out = {}
    for T in itertools.product((0, 1), repeat=len(ps)):
        pos = sum(n // p for p, t in zip(ps, T) if t) % n
        assert pos not in out
        out[pos] = (-1) ** sum(T)
    return out

def in_W_bruteforce(x):
    """x in W_n = sum_p V_p (rational span), via rank comparison over Fractions"""
    n = len(x); basis = []
    for p in fac(n):
        d = n // p
        for r in range(d):
            basis.append([1 if i % d == r else 0 for i in range(n)])
    def rank(M):
        M = [[Fr(v) for v in row] for row in M]; r = 0; cols = len(M[0]) if M else 0
        for c in range(cols):
            piv = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
            if piv is None: continue
            M[r], M[piv] = M[piv], M[r]
            for i in range(len(M)):
                if i != r and M[i][c] != 0:
                    t = M[i][c] / M[r][c]; M[i] = [a - t * b for a, b in zip(M[i], M[r])]
            r += 1
        return r
    return rank(basis + [x]) == rank(basis)

def outside_by_f(x):
    n = len(x); f = fvec(n)
    return any(sum(c * x[(j + k) % n] for k, c in f.items()) != 0 for j in range(n))

def T1():
    tot = 0
    for n in (4, 6, 10, 12, 15, 18, 30):
        ps = list(fac(n))
        for t in range(60):
            if t % 2:
                x = [0] * n
                for p in ps:
                    d = n // p; v = [rnd.randint(0, 2) for _ in range(d)]
                    x = [a + v[i % d] for i, a in enumerate(x)]
                if t % 4 == 1: x[rnd.randrange(n)] += rnd.choice((0, 1))
            else:
                x = [rnd.randint(0, 2) for _ in range(n)]
            assert outside_by_f(x) == (not in_W_bruteforce(x)), (n, x)
            tot += 1
    for n in (210, 2310, 30030):
        f = fvec(n); assert len(f) == 2 ** len(fac(n)) and set(f.values()) <= {1, -1}
    print('T1 characterisation agrees on', tot, 'vectors; |supp f| = 2^omega for n = 210, 2310, 30030')

# ---------------- T2: literal grammar for the outside-W_n language
def outside_grammar(n):
    """Construction of audit sec. 1: S -> S_j; for each j a one-counter-style grammar
    over the sorted support gaps with signs; free gaps via shared Free[i,k]."""
    G = {'Bs': [(), ('b', 'Bs')], 'Bp': [('b', 'Bs')]}
    def Free(i, k):
        nm = 'Free[%d,%d]' % (i, k)
        if nm not in G:
            G[nm] = [()] if i == k else [('a', 'Bs', Free(i + 1, k))]
        return nm
    f = fvec(n); S = []
    for j in range(n):
        supp = sorted(((j + k) % n, c) for k, c in f.items())
        gaps = [g for g, _ in supp]; sign = dict(supp); m = len(gaps)
        # symbols: for support gap t (index into gaps), its b-run carries sign[t].
        # Z[t,u] : balanced string from "inside run t" (after its a) to "inside run u" (before end of run u),
        #          where the material in between includes a + full intermediate gaps.
        # Approach: treat each support run as a unary string of signed symbols, separated by
        # 'sep' segments: sep(t) = a Bs ... a (free gaps between support gap t and t+1, then the a of t+1).
        # Words with weighted sum = k > 0 are  Z (+ Z)^k with Z balanced; similarly for k < 0.
        # Balanced Z between cut points (t,u): Z[t,u] -> eps (t == u) | sep-move | + Z - Z | - Z + Z
        # implemented position-indexed: Bal[t,u] derives: (rest of run t) sep(t) run(t+1) ... sep(u-1) (prefix of run u)
        # with net sum 0.
        def sep(t):  # from end of run t to start of run t+1: free gaps strictly between, then 'a'
            nm = 'Sep_%d[%d]' % (j, t)
            if nm not in G:
                G[nm] = [(Free(gaps[t] + 1, gaps[t + 1]), 'a')]
            return nm
        sym = lambda t: 'b'
        def Bal(t, u):
            nm = 'Bal_%d[%d,%d]' % (j, t, u)
            if nm in G: return nm
            G[nm] = []
            rules = []
            if t == u:
                rules.append(())
            else:
                # first symbol is a sep crossing (no b at the start of rest-of-run t)
                rules.append((sep(t), Bal(t + 1, u)))
            # first symbol is a b in run t with sign s; it is matched by an opposite b in run v>=t
            for v in range(t, u + 1):
                if sign[gaps[v]] == -sign[gaps[t]]:
                    # b(run t)  Bal(t,v)  b(run v)  Bal(v,u)
                    rules.append(('b', Bal(t, v), 'b', Bal(v, u)))
            G[nm] = rules
            return nm
        # positive: total over support = k >= 1:  Pre Bal(0,t1) b Bal(t1,t2) b ... Bal(tk, m-1) Post
        # where each listed b sits in a run of sign +.  Use Tail+[t] -> Bal(t, m-1) | Bal(t,v) b Tail+[v] (sign[v]=+)
        for sg in (1, -1):
            def Tail(t, sg=sg):
                nm = 'Tail%+d_%d[%d]' % (sg, j, t)
                if nm in G: return nm
                G[nm] = []
                rules = [(Bal(t, m - 1),)]
                for v in range(t, m):
                    if sign[gaps[v]] == sg:
                        rules.append((Bal(t, v), 'b', Tail(v)))
                G[nm] = rules
                return nm
            nm = 'Top%+d_%d' % (sg, j)
            body = []
            for v in range(0, m):
                if sign[gaps[v]] == sg:
                    body.append((Free(0, gaps[0]), 'a', Bal(0, v), 'b', Tail(v), Free(gaps[-1] + 1, n)))
            G[nm] = body
            S.append((nm,))
    G['S'] = S
    return G

def T2():
    for n, B, lim in ((4, 4, None), (6, 3, None), (10, 2, None)):
        G = outside_grammar(n); P = Parser(G, 'S'); bad = 0; cnt = 0
        for x in itertools.product(range(B), repeat=n):
            exp = not in_W_bruteforce(list(x)); got = P.accepts(word_of(x)); cnt += 1
            if exp != got: bad += 1
        print('T2 n=%d entries<%d: %d vectors, disagreements %d, grammar (rules, nonterminals) = %s'
              % (n, B, cnt, bad, size(G)))
    for n in (30, 60):
        G = outside_grammar(n); print('T2 size only, n=%d: (rules, nonterminals) = %s' % (n, size(G)))

# ---------------- T3: Spine Lemma, literal grammar
SIGNS = ['<', '=', '>']
def sgn(a): return '<' if a < 0 else ('=' if a == 0 else '>')
def neg(c): return frozenset({'<': '>', '>': '<', '=': '='}[t] for t in c)

def random_flat_pattern(n, k):
    for _ in range(200):
        chords = []; used = set()
        for _ in range(k):
            o1 = rnd.randrange(n); ln = rnd.randint(1, n - 1)
            arc = {(o1 + t) % n for t in range(ln + 1)}
            if arc & used: continue
            used |= arc
            c = frozenset(rnd.sample(SIGNS, rnd.randint(1, 2)))
            chords.append((o1, o1 + ln, c))
        if chords: return chords
    return None

def satisfies(x, pi, s):
    n = len(x)
    return all(sgn(x[(s + o1) % n] - x[(s + o2) % n]) in c for o1, o2, c in pi)

def spine_grammar(n, Pi, repaired):
    G = {'Bs': [(), ('b', 'Bs')]}
    def Free(i, k):
        nm = 'F[%d,%d]' % (i, k)
        if nm not in G: G[nm] = [()] if i == k else [('a', 'Bs', Free(i + 1, k))]
        return nm
    def E(u, v):  # b^m Free[u+1,v] a b^m
        nm = 'E[%d,%d]' % (u, v)
        if nm not in G:
            G[nm] = [('b', nm, 'b'), (Free(u + 1, v), 'a')]
        return nm
    def Gad(u, v, c):  # a b^y Free[u+1,v] a b^z with sign(y-z) in c
        nm = 'G%s[%d,%d]' % (''.join(sorted(c)), u, v)
        if nm in G: return nm
        rules = []
        if '=' in c: rules.append(('a', E(u, v)))
        if '>' in c:
            g = 'Gt[%d,%d]' % (u, v); G[g] = [('b', g), ('b', E(u, v))]; rules.append(('a', g))
        if '<' in c:
            g = 'Lt[%d,%d]' % (u, v); G[g] = [(E(u, v), 'b', 'Bs')]; rules.append(('a', g))
        G[nm] = rules; return nm
    def Wrap(u, v, c, inner):  # a b^y inner a b^z, sign(y-z) in c ; inner is a tuple of symbols
        key = 'W%s[%d,%d|%s]' % (''.join(sorted(c)), u, v, '|'.join(inner))
        if key in G: return key
        Ein = key + 'E'; G[Ein] = [('b', Ein, 'b'), inner + ('a',)]
        rules = []
        if '=' in c: rules.append(('a', Ein))
        if '>' in c: g = key + 'gt'; G[g] = [('b', g), ('b', Ein)]; rules.append(('a', g))
        if '<' in c: g = key + 'lt'; G[g] = [(Ein, 'b', 'Bs')]; rules.append(('a', g))
        G[key] = rules; return key
    S = []
    for pidx, pi0 in enumerate(Pi):
        pi = pi0
        if repaired:   # re-anchor at the first chord: s -> s + o1_e
            e = pi0[0][0]; pi = [((o1 - e) % n, (o1 - e) % n + (o2 - o1), c) for o1, o2, c in pi0]
        for s in range(n):
            lin = []; wrap = None
            for o1, o2, c in pi:
                # does the forward arc from s+o1 to s+o2 cross the word boundary?
                start = (s + o1) % n; length = o2 - o1
                if start + length <= n - 1:
                    lin.append((start, start + length, c))
                else:
                    u = (start + length) % n; v = start
                    wrap = (u, v, neg(c) if repaired else c)
            ends = {}
            for u, v, c in lin: ends[u] = ('L', v, c); ends[v] = ('R', u, c)
            # N spine: gaps s..j-1 ; P spine: gaps i..s-1
            def N(j, s=s, ends=ends, pidx=pidx):
                nm = 'N%d[%d,%d]' % (pidx, s, j)
                if nm in G: return nm
                G[nm] = []
                rules = []
                if j == s: rules.append(())
                else:
                    g = j - 1
                    if g not in ends: rules.append((N(j - 1), 'a', 'Bs'))
                    elif ends[g][0] == 'R' and ends[g][1] >= s:
                        u = ends[g][1]; rules.append((N(u), Gad(u, g, ends[g][2])))
                G[nm] = rules; return nm
            def P(i, s=s, ends=ends, pidx=pidx):
                nm = 'P%d[%d,%d]' % (pidx, i, s)
                if nm in G: return nm
                G[nm] = []
                rules = []
                if i == s: rules.append(())
                else:
                    if i not in ends: rules.append(('a', 'Bs', P(i + 1)))
                    elif ends[i][0] == 'L' and ends[i][1] <= s - 1:
                        v = ends[i][1]; rules.append((Gad(i, v, ends[i][2]), P(v + 1)))
                G[nm] = rules; return nm
            if wrap is None:
                S.append((P(0), N(n)))
            else:
                u, v, c = wrap
                if not (u < s and s <= v):   # s must lie in [u+1, v]
                    continue
                inner = (P(u + 1), N(v))
                S.append((Free(0, u), Wrap(u, v, c, inner), Free(v + 1, n)))
    G['S'] = S
    return G

def T3():
    stats = {False: [0, 0, 0], True: [0, 0, 0]}
    for trial in range(36):
        n = rnd.choice((4, 5, 6))
        Pi = [p for p in (random_flat_pattern(n, rnd.randint(1, 3)) for _ in range(rnd.randint(1, 2))) if p]
        if not Pi: continue
        B = 3 if n <= 5 else 2
        vecs = list(itertools.product(range(B), repeat=n))
        for rep in (False, True):
            G = spine_grammar(n, Pi, rep); P = Parser(G, 'S')
            for x in vecs:
                exp = any(satisfies(x, pi, s) for pi in Pi for s in range(n))
                got = P.accepts(word_of(x))
                st = stats[rep]; st[0] += 1
                if got and not exp: st[1] += 1
                if exp and not got: st[2] += 1
    for rep in (False, True):
        t, fa, fr = stats[rep]
        print('T3 Spine grammar %s: %d tests, unsound %d, incomplete %d'
              % ('repaired (re-anchor + reversed sign)' if rep else 'as written', t, fa, fr))
    # targeted G2 / G3 examples
    n = 5
    for Pi, lab in (([(3, 5, frozenset('<'))], 'arc ends at offset 0 (G2)'),
                    ([(3, 6, frozenset('<'))], 'arc contains offset 0 inside (G2)'),
                    ([(0, 2, frozenset('<')), (3, 4, frozenset('>'))], 'second chord wraps (G3)')):
        res = []
        for rep in (False, True):
            P = Parser(spine_grammar(n, [Pi], rep), 'S'); bad = 0
            for x in itertools.product(range(3), repeat=n):
                if P.accepts(word_of(x)) != any(satisfies(x, Pi, s) for s in range(n)): bad += 1
            res.append(bad)
        print('T3 targeted, %s: disagreements as written %d, repaired %d' % (lab, res[0], res[1]))

# ---------------- T4: Proposition L'
def types(n, p):
    a = fac(n)[p]; pa = p ** a; d = n // p
    def ty(i):
        i %= n
        if i == 0: return 1
        if i % d == 0: return 2
        if i % pa == 0: return 3
        return 4
    return ty, pa, d

def patterns_Lprime(n, p):
    ty, pa, d = types(n, p)
    qs = [q for q in fac(n) if q != p]; m = min(qs)
    A = [(0, pa)] + [(n // q, n // q + pa) for q in qs]
    i0 = n // m + 2 * pa
    pA = (i0, i0 + d)
    B = [(d + o1, d + o2) for o1, o2 in A]
    i0b = d + n // m + pa + 1
    while i0b % pa: i0b += 1
    pB = (i0b, i0b + d)
    p12 = (n - d, n)
    spike = [(0, 1)] + [(n // q, n // q + 1) for q in fac(n)]
    return {'A+p34': (A, pA), 'B+p34': (B, pB), 'B+p12': (B, p12), 'spike': (spike, None)}

def flat(arcs, n):
    used = set()
    for o1, o2 in arcs:
        if not (0 <= o1 < n and 0 < o2 - o1 < n): return False
        arc = {(o1 + t) % n for t in range(o2 - o1 + 1)}
        if arc & used: return False
        used |= arc
    return True

def T4(limit=20000):
    cnt = 0
    for n in range(105, limit + 1, 2):
        f = fac(n)
        if len(f) < 3: continue
        for p in f:
            ty, pa, d = types(n, p); P = patterns_Lprime(n, p)
            for name, (anch, pc) in P.items():
                arcs = anch + ([pc] if pc else [])
                assert flat(arcs, n), (n, p, name)
            A, pA = P['A+p34']; assert ty(0) == 1 and all(ty(o1) == 3 and ty(o2) == 3 for o1, o2 in A[1:]) and ty(A[0][1]) == 3
            assert ty(pA[0]) == 3 and ty(pA[1]) == 4
            B, pB = P['B+p34']; assert ty(B[0][0]) == 2 and ty(B[0][1]) == 4 and all(ty(o1) == 4 and ty(o2) == 4 for o1, o2 in B[1:])
            assert ty(pB[0]) == 3 and ty(pB[1]) == 4
            assert ty(n - d) == 2 and ty(n) == 1
            cnt += 1
    print("T4 Prop. L' types and flatness: %d pairs (n,p), odd n <= %d, omega >= 3: all pass" % (cnt, limit))
    # full sign check on order types for some n, rotations included, against primitivity
    def primitive_vec(x):
        n = len(x)
        return all(any(x[i] != x[(i + n // q) % n] for i in range(n)) for q in fac(n))
    tot = 0
    for n in (105, 165, 195, 231, 255, 315, 1155):
        for p in fac(n):
            ty, pa, d = types(n, p); Pt = patterns_Lprime(n, p)
            for u in itertools.product(range(4), repeat=4):
                s = rnd.randrange(n)
                x = [0] * n
                for i in range(n): x[(s + i) % n] = u[ty(i) - 1]
                prim = primitive_vec(x)
                ok = False
                for name, (anch, pc) in Pt.items():
                    for sigma in ('<', '>'):
                        chords = [(anch[0][0], anch[0][1], {sigma})] + [(o1, o2, {'<', '=', '>'} - {sigma}) for o1, o2 in anch[1:]]
                        if pc: chords.append((pc[0], pc[1], {'<', '>'}))
                        if all(sgn(x[(s + o1) % n] - x[(s + o2) % n]) in c for o1, o2, c in chords):
                            ok = True
                # soundness of anchor patterns: if a pattern holds the vector must be primitive
                if ok: assert prim, (n, p, u)
                if prim: assert ok, (n, p, u)
                tot += 1
    print("T4 full check on all 256 value tuples (u1..u4 in 0..3), random rotation, n in 105..1155, every p:", tot, 'cases, pass')

if __name__ == '__main__':
    T1(); T2(); T3(); T4()
