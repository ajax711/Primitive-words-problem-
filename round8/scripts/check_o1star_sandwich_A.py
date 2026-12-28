#!/usr/bin/env python3
"""A3 (Round 8), o1star-sandwich-A.md. Standard library only.
Certificate U1: a cyclic token word prod_{i in Z_n} a b^{x_i} (x_i >= 1) has an axis t such that the window-1 pattern
P in {(-,+,0), (+,-,0)} of cmp_i = sign(x_i - x_{t-i}) occurs exactly once over i in Z_n.
Modes:
  prop  PMAX RMAX   Prop. S: axis t = p-2 gives count exactly 1 on O1*(p,R) for all 3 <= p < R <= RMAX, p <= PMAX, gcd = 1
                    (token words with random alpha != beta, both orders), and the unique position is the CRT point.
  cfg   LMAX        explicit linear CFG G_I u G_II (Earley, cfg.py) == definition on every word of (ab+)^+ of length <= LMAX,
                    plus soundness: no non-primitive word accepted, and Earley accepts canonical rotations of small O1* words.
Runtime: 'prop 25 60' ~ 20 s; 'cfg 13' ~ 1 min.
"""
import sys, os, random, itertools
from math import gcd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cfg import Parser

def sgn(x): return (x > 0) - (x < 0)
PATS = [(-1, 1, 0), (1, -1, 0)]
def star(P): return tuple(-s for s in reversed(P))

def count(x, t, P):
    n = len(x); c = [sgn(x[i] - x[(t - i) % n]) for i in range(n)]
    return sum(1 for i in range(n) if (c[(i - 1) % n], c[i], c[(i + 1) % n]) == P)

def o1(p, R, al, be):
    return [be if (i % p == 0 or i % R == 0) else al for i in range(p * R)]

def prop(PMAX, RMAX):
    bad = 0; tested = 0
    for p in range(3, PMAX + 1):
        for R in range(p + 1, RMAX + 1):
            if gcd(p, R) != 1: continue
            n = p * R
            for _ in range(2):
                al, be = random.sample(range(1, 50), 2)
                x = o1(p, R, al, be); s = sgn(be - al)
                P = (-s, s, 0)
                cmp = [sgn(x[i] - x[(p - 2 - i) % n]) for i in range(n)]
                occ = [i for i in range(n) if (cmp[(i - 1) % n], cmp[i], cmp[(i + 1) % n]) == P]
                # predicted position: p >= 4: i = 0 mod p, i = p-1 mod R ; p = 3: i = 0 mod R, i = -1 mod p
                pred = [i for i in range(n) if ((p >= 4 and i % p == 0 and i % R == (p - 1) % R) or
                                                (p == 3 and i % R == 0 and i % p == p - 1))]
                tested += 1
                if occ != pred or len(occ) != 1: bad += 1; print("FAIL", p, R, al, be, occ, pred)
    print("prop: tested", tested, "instances, failures", bad)

# ---------------- explicit linear CFG ----------------
def build(Pset):
    """Linear CFG for L'_I (axis j <-> n-1-j) and L'_II (axis j <-> -j) with 'pattern set count == 1'.
    Count over Z_n = sum over left-half windows of [w in Pset] + [w* in Pset] + sum over fixed points of [w in Pset]."""
    G = {}
    def inc(c, w, fixed=False):
        k = (w in Pset) + (0 if fixed else (star(w) in Pset))
        return min(2, c + k)
    # state: (mode, f, a, b, c, j1)  mode 'I' or 'II'; for I: f = cmp_0, j1 = number of pairs done (capped at 2)
    def upd(st, s):
        mode, f, a, b, c, j = st
        if mode == 'I':
            if j == 0: return ('I', s, None, s, c, 1)
            if j == 1: return ('I', f, b, s, inc(c, (-f, f, s)), 2)
            return ('I', f, b, s, inc(c, (a, b, s)), 2)
        else:  # II: cmp_0 = 0 is the fixed point; j = pairs done
            if j == 0: return ('II', None, 0, s, inc(c, (-s, 0, s), True), 1)
            return ('II', None, b, s, inc(c, (a, b, s)), 2)
    def end_even_I(st):  # X -> eps
        mode, f, a, b, c, j = st
        if j == 0: return None
        if j == 1: return inc(c, (-f, f, -f))
        return inc(c, (a, b, -b))
    def end_mid_I(st):  # X -> a b+ (middle fixed token)
        mode, f, a, b, c, j = st
        if j == 0: return inc(c, (0, 0, 0), True)
        if j == 1: return inc(inc(c, (-f, f, 0)), (f, 0, -f), True)
        return inc(inc(c, (a, b, 0)), (b, 0, -b), True)
    def end_eps_II(st):  # n odd: last pair j=h, window at h = (cmp_{h-1}, cmp_h, -cmp_h)
        mode, f, a, b, c, j = st
        if j == 0: return inc(c, (0, 0, 0), True)  # n = 1
        return inc(c, (a, b, -b))
    def end_mid_II(st):  # n even: middle fixed token h
        mode, f, a, b, c, j = st
        if j == 0: return inc(inc(c, (0, 0, 0), True), (0, 0, 0), True)  # n = 2
        return inc(inc(c, (a, b, 0)), (b, 0, -b), True)
    states = set(); todo = [('I', None, None, None, 0, 0), ('II', None, None, None, 0, 0)]
    while todo:
        st = todo.pop()
        if st in states: continue
        states.add(st)
        for s in (-1, 0, 1): todo.append(upd(st, s))
    name = lambda tag, st: tag + repr(st)
    G['Bp'] = [('b',), ('b', 'Bp')]
    for st in states:
        X = name('X', st); G[X] = []
        for s in (-1, 0, 1):
            st2 = upd(st, s); H = name('H', st2)
            G[H] = [(name('X', st2), 'a')]          # H -> X' a  (inner part, then the right token's a)
            Ge = name('Ge', st2); Gg = name('Gg', st2); Gl = name('Gl', st2); Kg = name('Kg', st2); Kl = name('Kl', st2)
            G[Ge] = [('b', Ge, 'b'), ('b', H, 'b')]
            G[Kg] = [('b', Kg), ('b', H)]; G[Gg] = [('b', Gg, 'b'), ('b', Kg, 'b')]
            G[Kl] = [(Kl, 'b'), (H, 'b')]; G[Gl] = [('b', Gl, 'b'), ('b', Kl, 'b')]
            G[X].append(('a', {0: Ge, 1: Gg, -1: Gl}[s]))
        if st[0] == 'I':
            if end_even_I(st) == 1: G[X].append(())
            if end_mid_I(st) == 1: G[X].append(('a', 'Bp'))
        else:
            if end_eps_II(st) == 1: G[X].append(())
            if end_mid_II(st) == 1: G[X].append(('a', 'Bp'))
    G['S'] = [(name('X', ('I', None, None, None, 0, 0)),),
              ('a', 'Bp', name('X', ('II', None, None, None, 0, 0)))]
    return G

def tokens(w):
    if not w or w[0] != 'a' or w[-1] != 'b' or 'aa' in w: return None
    return [len(r) for r in w.split('a')[1:]]

def is_prim(w):
    n = len(w); return all(w != w[d:] + w[:d] for d in range(1, n) if n % d == 0)

def defn(w, Pset):
    x = tokens(w)
    if x is None: return False
    n = len(x)
    return any(sum(count(x, t, P) for P in Pset) == 1 for t in (n - 1, 0))

def cfgtest(LMAX):
    for Pset in ([PATS[0]], [PATS[1]]):
        G = build(set(Pset)); P = Parser(G, 'S'); mism = 0; acc = 0; nonprim_acc = 0; tot = 0
        for L in range(1, LMAX + 1):
            for t in itertools.product('ab', repeat=L):
                w = ''.join(t)
                if tokens(w) is None: continue
                tot += 1
                e = P.accepts(w); d = defn(w, Pset)
                if e != d: mism += 1; print("MISMATCH", Pset, w, e, d)
                acc += e
                if e and not is_prim(w): nonprim_acc += 1
        print("cfg", Pset, ": nonterminals", len(G), "words", tot, "accepted", acc, "mismatches", mism,
              "non-primitive accepted", nonprim_acc)
    # canonical rotations of small O1* words accepted by Earley
    ok = 0; tried = 0
    for (p, R) in [(3, 4), (3, 5), (4, 5), (3, 7), (5, 6)]:
        for (al, be) in [(1, 2), (2, 1), (1, 3)]:
            x = o1(p, R, al, be); n = p * R; t = p - 2
            # re-index j = i - s so that axis becomes n-1 (form I) or 0 (form II)
            for s in range(n):
                tt = (t - 2 * s) % n
                if tt in (n - 1, 0): break
            y = x[s:] + x[:s]; w = ''.join('a' + 'b' * v for v in y)
            sg = sgn(be - al); Pset = {(-sg, sg, 0)}
            tried += 1; ok += Parser(build(Pset), 'S').accepts(w)
    print("Earley accepts canonical rotations of O1* words:", ok, "/", tried)

if __name__ == '__main__':
    if sys.argv[1] == 'prop': prop(int(sys.argv[2]), int(sys.argv[3]))
    else: cfgtest(int(sys.argv[2]))
