#!/usr/bin/env python3
"""Agent A, round 8, wave 9: the parity-sign fold certificate PS covers F_dbl (all j >= 2).
PS(w): w has >= 1 letter b; cut w cyclically into tokens a^{r_i} b (i in Z_n, n = #b). Some reflection
i -> c - i of Z_n has exactly r in {1,2,4} mismatched chords {i, c-i} (r_i != r_{c-i}), and either n is odd,
or (n/2 even and c odd) or (n/2 odd and c even), and the chord counts by (index parity, excess sign) are
unbalanced: #(even, s) != #(odd, -s) for some sign s. Chord index m: for c odd chord m = {(c-1)/2 - m, (c+1)/2 + m},
m = 0..n/2-1; for c even chord m = {c/2 - m, c/2 + m}, m >= 1. Sign s = sign(r_left - r_right).
Checks (stdlib, ~1-2 min with defaults): (1) soundness over all binary necklaces of length <= MAXN;
(2) a generated CFG for the linear forms agrees with the linear predicate on all words of length <= GN;
(3) containment of F_dbl(j, L, D, E) for 2 <= j <= 40 and random L, D != E (all rotations sampled)."""
import itertools, os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cfg import Parser
MAXN = int(os.environ.get('MAXN', 20)); GN = int(os.environ.get('GN', 12))

def prim(w):
    n = len(w); return all(w != w[d:] + w[:d] for d in range(1, n) if n % d == 0)

def tokens(w):
    """run vector r (a-run before each b) of the cyclic word, starting after some b; None if no b."""
    if 'b' not in w: return None
    k = w.index('b'); v = w[k + 1:] + w[:k + 1]       # v ends with b
    return [len(t) for t in v.split('b')[:-1]]

def chords(x, c):
    n = len(x); out = []
    if c % 2:
        for m in range((n + 1) // 2):
            l = ((c - 1) // 2 - m) % n; r = ((c + 1) // 2 + m) % n
            if l == r or (m > 0 and l == ((c + 1) // 2 + m - 1) % n): break
            if x[l] != x[r]: out.append((m, 1 if x[l] > x[r] else -1))
    else:
        for m in range(1, (n + 1) // 2 + 1):
            l = (c // 2 - m) % n; r = (c // 2 + m) % n
            if 2 * m > n or l == r: break
            if x[l] != x[r]: out.append((m, 1 if x[l] > x[r] else -1))
    return out

def ok_axis(n, c, ch):
    if len(ch) not in (1, 2, 4): return False
    if n % 2: return True
    if (c % 2 == 1) != ((n // 2) % 2 == 0): return False
    cnt = {}
    for m, s in ch: cnt[(m % 2, s)] = cnt.get((m % 2, s), 0) + 1
    return any(cnt.get((0, s), 0) != cnt.get((1, -s), 0) for s in (1, -1))

def PS(w):
    x = tokens(w)
    if x is None: return False
    n = len(x)
    return any(ok_axis(n, c, chords(x, c)) for c in range(n))

def soundness():
    bad = 0; hit = 0
    for N in range(1, MAXN + 1):
        seen = set()
        for t in itertools.product('ab', repeat=N):
            w = ''.join(t)
            if w in seen: continue
            seen.update(w[i:] + w[:i] for i in range(N))
            if PS(w):
                hit += 1
                if not prim(w): bad += 1; print('UNSOUND', w)
    print(f'(1) soundness, necklaces of length <= {MAXN}: {hit} in PS, {bad} non-primitive')

def fdbl(j, L, D, E):
    n = 6 * j
    return ''.join('a' * (L + D * (i % (2 * j) == 0) + E * (i % (3 * j) == 1)) + 'b' for i in range(n))

def containment():
    random.seed(7); miss = tot = 0
    for j in range(2, 41):
        for _ in range(12):
            L = random.randint(1, 30); D = random.randint(1, 30); E = random.randint(1, 30)
            if D == E: continue
            w = fdbl(j, L, D, E); r = random.randrange(len(w)); w = w[r:] + w[:r]
            tot += 1
            if not PS(w): miss += 1; print('MISS', j, L, D, E)
    print(f'(3) F_dbl containment, 2 <= j <= 40: {tot} words, {miss} missed')

# ---------- generated grammar for the linear forms ----------
# odd c:  A_0 b A_1 b ... A_{n-1} b with chords (m, n-1-m), n even; innermost m = n/2-1 must be odd (n/2 even)
#         n odd is realised by the even-c form below with an odd number of tokens.
# even c: A_0 b A_1 b ... A_{n-1} b with A_0 fixed, chords (m, n-m); n even: centre A_{n/2} fixed, n/2 odd;
#         n odd: innermost chord ((n-1)/2, (n+1)/2) adjacent, no balance condition.
def gen_grammar():
    G = {}; states = []
    def key(p, cnt): return f'S{p}_' + '_'.join(map(str, cnt))
    # cnt = (even+, even-, odd+, odd-), total <= 4
    allc = [c for c in itertools.product(range(5), repeat=4) if sum(c) <= 4]
    def add(cnt, p, s):
        i = (0 if p == 0 else 2) + (0 if s == 1 else 1); c = list(cnt); c[i] += 1
        return tuple(c) if sum(c) <= 4 else None
    def final_ok(cnt, need_balance_fail):
        if sum(cnt) not in (1, 2, 4): return False
        if not need_balance_fail: return True
        e1, e2, o1, o2 = cnt
        return e1 != o2 or e2 != o1
    G['Aa'] = [('a', 'Aa'), ()]                       # free a-run
    def chord_rules(inner, nt_prefix):
        """returns dict kind -> nonterminal generating A inner A' with relation kind"""
        Eq, Lg, Lg1, Rg, Rg1 = (nt_prefix + s for s in ('Eq', 'Lg', 'Lg1', 'Rg', 'Rg1'))
        G[Eq] = [('a', Eq, 'a'), inner]
        G[Lg] = [('a', Lg, 'a'), ('a', Lg1)]; G[Lg1] = [('a', Lg1), inner]
        G[Rg] = [('a', Rg, 'a'), (Rg1, 'a')]; G[Rg1] = [(Rg1, 'a'), inner]
        return {0: Eq, 1: Lg, -1: Rg}
    # odd-c form: Top_odd -> X[p=0,cnt=0] 'b';  X[p,cnt] -> chord m with inner = ('b',) if innermost else ('b', X[1-p,cnt'], 'b')
    for form in ('o', 'e'):
        for cnt in allc:
            for p in (0, 1):
                nt = form + key(p, cnt); G.setdefault(nt, [])
        for cnt in allc:
            for p in (0, 1):
                nt = form + key(p, cnt)
                for s in (0, 1, -1):
                    c2 = cnt if s == 0 else add(cnt, p, s)
                    if c2 is None: continue
                    pref = f'{nt}_{s}_'
                    # continue deeper
                    inner = ('b', form + key(1 - p, c2), 'b')
                    G[nt].append((chord_rules(inner, pref + 'c')[s],))
                    # innermost
                    if form == 'o':
                        if p == 1 and final_ok(c2, True):
                            G[nt].append((chord_rules(('b',), pref + 'i')[s],))
                    else:
                        # n odd: innermost chord adjacent (m = (n-1)/2), no balance needed
                        if final_ok(c2, False):
                            G[nt].append((chord_rules(('b',), pref + 'i')[s],))
                        # n even: centre fixed token, centre index n/2 = m+1 must be odd -> m even
                        if p == 0 and final_ok(c2, True):
                            G[nt].append((chord_rules(('b', 'Aa', 'b'), pref + 'f')[s],))
    z = (0, 0, 0, 0)
    G['Top'] = [('o' + key(0, z), 'b'), ('Aa', 'b', 'e' + key(1, z), 'b')]
    # even form with n = 1 or 2 tokens has no chord: excluded (r >= 1 needed)
    return G

def linpred(w):
    if not w.endswith('b'): return False
    x = [len(t) for t in w.split('b')[:-1]]; n = len(x)
    # odd form: axis with chords (m, n-1-m): c = n-1 in these coordinates (left = m... ) -> use c = -1 mod n
    def chords_lin_odd():
        return [(m, 1 if x[m] > x[n - 1 - m] else -1) for m in range(n // 2) if x[m] != x[n - 1 - m]]
    def chords_lin_even():
        return [(m, 1 if x[m] > x[n - m] else -1) for m in range(1, (n + 1) // 2 + (0 if n % 2 else 0)) if 2 * m < n and x[m] != x[n - m]]
    res = False
    if n % 2 == 0 and n >= 2:
        ch = chords_lin_odd()
        if len(ch) in (1, 2, 4) and (n // 2) % 2 == 0:
            cnt = {}
            for m, s in ch: cnt[(m % 2, s)] = cnt.get((m % 2, s), 0) + 1
            if any(cnt.get((0, s), 0) != cnt.get((1, -s), 0) for s in (1, -1)): res = True
    if n >= 3:
        ch = chords_lin_even()
        if len(ch) in (1, 2, 4):
            if n % 2: res = True
            elif (n // 2) % 2 == 1:
                cnt = {}
                for m, s in ch: cnt[(m % 2, s)] = cnt.get((m % 2, s), 0) + 1
                if any(cnt.get((0, s), 0) != cnt.get((1, -s), 0) for s in (1, -1)): res = True
    return res

def check_grammar():
    P = Parser(gen_grammar(), 'Top'); diff = 0; cnt = 0
    for N in range(1, GN + 1):
        for t in itertools.product('ab', repeat=N):
            w = ''.join(t); g = P.accepts(w); p = linpred(w); cnt += p
            if g != p:
                diff += 1
                if diff < 5: print('GRAMMAR MISMATCH', w, g, p)
    print(f'(2) generated grammar vs linear predicate, words <= {GN}: {cnt} members, {diff} mismatches')

def powers():
    # (4) every proper power v^k, |v| <= 10, 2 <= k, |v^k| <= 60, is rejected
    bad = tot = 0
    for d in range(1, 11):
        for t in itertools.product('ab', repeat=d):
            v = ''.join(t)
            for k in range(2, 60 // d + 1):
                tot += 1
                if PS(v * k): bad += 1; print('POWER ACCEPTED', v, k)
    print(f'(4) proper powers tested: {tot}, accepted: {bad}')

def o1():
    # (5) O1 = u(p,R) (marks pZ u RZ on Z_pR) and its block images a->ab^al, b->ab^be have exactly two
    # cyclic occurrences of 'bb' (binary) resp. of a b^be a b^be a (images), and are primitive
    from math import gcd
    def cc(w, f):
        ww = w + w[:len(f) - 1]; return sum(1 for i in range(len(w)) if ww[i:i + len(f)] == f)
    bad = tot = 0
    for p_ in range(3, 25):
        for R in range(p_ + 1, p_ + 30):
            if gcd(p_, R) != 1: continue
            u = ''.join('b' if (i % p_ == 0 or i % R == 0) else 'a' for i in range(p_ * R))
            tot += 1
            if not (cc(u, 'bb') == 2 and cc(u, 'bbb') == 0 and prim(u)): bad += 1
            for al, be in ((4, 5), (5, 4), (4, 7), (9, 6), (1, 2), (3, 1)):
                w = ''.join('a' + 'b' * (be if ch == 'b' else al) for ch in u)
                if cc(w, 'a' + 'b' * be + 'a' + 'b' * be + 'a') != 2: bad += 1
    print(f'(5) O1 instances {tot} (x7 words), failures {bad}')

if __name__ == '__main__':
    containment(); powers(); o1(); soundness(); check_grammar()
