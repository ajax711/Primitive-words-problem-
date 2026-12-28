#!/usr/bin/env python3
"""Nested anchor patterns for even n (agent B, round 8). Stdlib.
Family F'(n): x_s = u1, x_{s+n/2} = u2, all other gaps u3 (any rotation s, any values).
Pattern P_sigma (sigma in {<,>}), offsets from s, 0 <= s < n/2:
   anchor  {0, n/2}            sign(x_s - x_{s+n/2}) = sigma
   partner {n/q, n/2 - n/q}    sign(x_{s+n/q} - x_{s+n/2-n/q}) != sigma, for every odd prime q | n
 T1  laminarity (a chain), distinct endpoints, for all even n <= LIMIT with an odd prime factor
 T2  soundness of the pattern semantics: exhaustive over all y in {0,1,2}^n (n = 6, 10, 12, 14) and {0,1}^n
     (n = 18, 20, 30 sampled): every y satisfying P at some s is primitive
 T3  coverage: every primitive x in F'(n) satisfies P at some s (n = 30, 42, 60, 210, 2310; all value triples < 4)
 T4  literal position-indexed grammar: Earley on words; agreement with the semantics (n = 12, 30);
     label width (max number of labels per interval) for n up to 2310
Runtime about 3 minutes."""
import sys, os, itertools, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cfg import Parser, word_of, size
rnd = random.Random(8)
sys.setrecursionlimit(100000)

def fac(n):
    f = {}; q = 2
    while q * q <= n:
        while n % q == 0: f[q] = f.get(q, 0) + 1; n //= q
        q += 1
    if n > 1: f[n] = 1
    return f
def sgn(a): return '<' if a < 0 else ('=' if a == 0 else '>')
FLIP = {'<': '>', '>': '<', '=': '='}

def pattern(n, sigma):
    """list of chords (lo, hi, signset) with offsets from s; signset constrains sign(x_lo - x_hi)"""
    h = n // 2
    ch = [(0, h, {sigma})]
    allowed = {'<', '=', '>'} - {sigma}
    for q in sorted(fac(n)):
        if q == 2: continue
        a, b = n // q, h - n // q
        if a < b: ch.append((a, b, set(allowed)))
        else: ch.append((b, a, {FLIP[t] for t in allowed}))
    return ch

def is_chain(ch):
    iv = sorted(((lo, hi) for lo, hi, _ in ch), key=lambda t: t[0] - t[1])   # longest first
    pts = [p for lo, hi in iv for p in (lo, hi)]
    if len(set(pts)) != len(pts): return False
    return all(a[0] < b[0] and b[1] < a[1] for a, b in zip(iv, iv[1:]))

def satisfies(x, n, s, ch):
    return all(sgn(x[(s + lo) % n] - x[(s + hi) % n]) in c for lo, hi, c in ch)

def primitive(x):
    n = len(x)
    return all(any(x[i] != x[(i + n // p) % n] for i in range(n)) for p in fac(n))

def accepted(x):
    n = len(x)
    return any(satisfies(x, n, s, pattern(n, sg)) for sg in '<>' for s in range(n // 2))

def T1(limit=20000):
    c = 0
    for n in range(6, limit + 1, 2):
        if n & (n - 1) == 0: continue          # no odd prime
        for sg in '<>':
            assert is_chain(pattern(n, sg)), n
        c += 1
    print('T1 chain, distinct endpoints: all %d even n <= %d with an odd prime factor' % (c, limit))

def T2():
    for n, B in ((6, 3), (10, 3), (12, 3), (14, 3), (18, 2), (20, 2)):
        bad = acc = 0
        for y in itertools.product(range(B), repeat=n):
            if accepted(y):
                acc += 1
                if not primitive(y): bad += 1
        print('T2 n=%d entries<%d: accepted %d, accepted non-primitive %d' % (n, B, acc, bad))
    for n in (30, 42, 60):
        bad = acc = 0
        for t in range(20000):
            # bias toward near-periodic vectors
            d = n // rnd.choice(list(fac(n)))
            base = [rnd.randint(0, 2) for _ in range(d)]
            y = [base[i % d] for i in range(n)]
            for _ in range(rnd.randint(0, 2)):
                y[rnd.randrange(n)] = rnd.randint(0, 2)
            if accepted(y):
                acc += 1
                if not primitive(y): bad += 1
        print('T2 n=%d, 20000 near-periodic random vectors: accepted %d, accepted non-primitive %d' % (n, acc, bad))

def T3():
    for n in (30, 42, 60, 210, 2310):
        miss = tot = 0
        for u in itertools.product(range(4), repeat=3):
            s = rnd.randrange(n)
            x = [u[2]] * n; x[s] = u[0]; x[(s + n // 2) % n] = u[1]
            if primitive(x):
                tot += 1
                if not accepted(x): miss += 1
        print("T3 n=%d: primitive members of F'(n) tested %d, missed %d" % (n, tot, miss))

def grammar(n):
    G = {'Bs': [(), ('b', 'Bs')]}
    def Free(i, k):
        nm = 'Free[%d,%d]' % (i, k)
        if nm not in G: G[nm] = [()] if i == k else [('a', 'Bs', Free(i + 1, k))]
        return nm
    S = []
    for sg in '<>':
        ch = pattern(n, sg)
        chain = sorted(ch, key=lambda t: t[0] - t[1])
        for s in range(n // 2):
            lin = [(s + lo, s + hi, c) for lo, hi, c in chain]
            def node(k):
                u, v, c = lin[k]
                nm = 'N%s[%d,%d]' % (sg, u, v)
                if nm in G: return nm
                if k + 1 < len(lin):
                    u2, v2, _ = lin[k + 1]
                    mid = (Free(u + 1, u2), node(k + 1), Free(v2 + 1, v), 'a')
                else:
                    mid = (Free(u + 1, v), 'a')
                Mn = 'M%s[%d,%d]' % (sg, u, v); G.setdefault(Mn, [])
                if mid not in G[Mn]: G[Mn].append(mid)
                E = 'E%s[%d,%d]' % (sg, u, v); G.setdefault(E, [('b', E, 'b'), (Mn,)])
                rules = []
                if '=' in c: rules.append(('a', E))
                if '>' in c:
                    g = 'Gt%s[%d,%d]' % (sg, u, v); G[g] = [('b', g), ('b', E)]; rules.append(('a', g))
                if '<' in c:
                    g = 'Lt%s[%d,%d]' % (sg, u, v); G[g] = [(E, 'b', 'Bs')]; rules.append(('a', g))
                G[nm] = rules
                return nm
            S.append((Free(0, s), node(0), Free(s + n // 2 + 1, n)))
    G['S'] = S
    return G

def label_width(G):
    per = {}
    for nm in G:
        if '[' not in nm: continue
        lab, iv = nm.split('[', 1)
        per.setdefault(iv, set()).add(lab)
    # determinism check: every M-node has exactly one rule (its interval fixes s)
    det = all(len(G[nm]) == 1 for nm in G if nm.startswith('M'))
    return max(len(v) for v in per.values()), det

def T4():
    for n, B, samp in ((12, 2, None), (12, 3, 20000), (30, 2, 3000)):
        G = grammar(n); P = Parser(G, 'S'); bad = cnt = 0
        if samp is None:
            vecs = itertools.product(range(B), repeat=n)
        else:
            vecs = []
            for t in range(samp):
                if t % 2:
                    s = rnd.randrange(n); u = [rnd.randint(0, 3) for _ in range(3)]
                    x = [u[2]] * n; x[s] = u[0]; x[(s + n // 2) % n] = u[1]
                else:
                    x = [rnd.randint(0, B - 1) for _ in range(n)]
                vecs.append(tuple(x))
        for x in vecs:
            cnt += 1
            if P.accepts(word_of(x)) != accepted(x): bad += 1
        print('T4 n=%d: %d vectors, grammar vs semantics disagreements %d, size %s' % (n, cnt, bad, size(G)))
    for n in (30, 60, 210, 390, 2310):
        G = grammar(n); w, det = label_width(G)
        print('T4 n=%d: label width %d (labels incl. pattern sign), M-nodes deterministic: %s, rules %d' % (n, w, det, size(G)[0]))

if __name__ == '__main__':
    T1(); T3(); T4(); T2()
