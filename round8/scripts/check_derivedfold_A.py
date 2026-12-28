#!/usr/bin/env python3
"""Agent A, round 8, wave 8: derived-sequence folds give CF sandwiches for the families T and F2.
Checks (stdlib; about 15 s with the defaults MAXN=20, GN=15):
 (1) soundness, exhaustive over all binary words of length <= MAXN: every word in the cyclic predicates
     Fold1odd, Sfold, Lfold, Two is primitive;
 (2) the explicit CFG for Lin_s and Lin_l (Earley, round8/scripts/cfg.py) equals the linear predicate on all
     words of length <= GN;
 (3) containment: every T word and every F2 word tested lies in one of the four languages.
"""
import itertools, sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cfg import Parser
MAXN = int(os.environ.get('MAXN', 20)); GN = int(os.environ.get('GN', 15))

def prim(w):
    n = len(w)
    return all(w != w[d:] + w[:d] for d in range(1, n) if n % d == 0)

def rot_all(w):
    return [w[i:] + w[:i] for i in range(len(w))]

# ---- letter-level fold with one or two mismatched pairs, odd length (family T)
def fold1odd(w):
    n = len(w)
    if n % 2 == 0: return False
    for c in range(n):   # reflection j -> c - j mod n
        m = sum(1 for j in range(n) if w[j] != w[(c - j) % n])
        if m in (2, 4): return True
    return False

# ---- cyclic decomposition into long b-runs (length >= 2) and intervals
def decomp(w):
    """Return (runs, intervals) in cyclic order: run_j followed by interval_j; None if no long run or no 'a'."""
    n = len(w)
    if 'a' not in w or 'bb' not in (w + w): return None
    # rotate so that w starts at the beginning of a long run
    ww = w + w
    for s in range(n):
        if ww[s] == 'b' and ww[s - 1 if s else n - 1] == 'a' and ww[s + 1] == 'b':
            break
    else:
        return None
    v = w[s:] + w[:s]
    runs, ints = [], []
    i = 0
    while i < n:
        j = i
        while j < n and v[j] == 'b': j += 1
        runs.append(j - i)                   # long run
        k = j
        # interval: up to next long run
        while k < n and not (v[k] == 'b' and k + 1 < n and v[k + 1] == 'b'):
            if v[k] == 'b' and k + 1 == n: break
            k += 1
        ints.append(v[j:k]); i = k
    # merge check: every interval starts and ends with 'a' and has no 'bb'
    for I in ints:
        if not I or I[0] != 'a' or I[-1] != 'a' or 'bb' in I: return None
    return runs, ints

def one_pair_nonantipodal(seq):
    q = len(seq)
    for t in range(q):
        M = [j for j in range(q) if seq[j] != seq[(t - j) % q]]
        if len(M) == 2:
            j1, j2 = M
            if not (q % 2 == 0 and (j2 - j1) % q == q // 2): return True
    return False

def one_pair_adjacent(seq):
    q = len(seq)
    if q < 3: return False
    for t in range(q):
        M = [j for j in range(q) if seq[j] != seq[(t - j) % q]]
        if len(M) == 2 and ((M[1] - M[0]) % q in (1, q - 1)): return True
    return False

def sfold(w, adj=False):
    d = decomp(w)
    if d is None: return False
    s = [I.count('b') for I in d[1]]
    return (one_pair_adjacent if adj else one_pair_nonantipodal)(s)

def lfold(w, adj=False):
    d = decomp(w)
    if d is None: return False
    return (one_pair_adjacent if adj else one_pair_nonantipodal)(d[0])

def two(w):
    d = decomp(w)
    return d is not None and len(d[0]) == 2 and not (len(w) % 2 == 0 and w[:len(w)//2] == w[len(w)//2:])

# ---- (1) soundness
def soundness():
    bad = 0; hits = [0, 0, 0, 0]
    for n in range(1, MAXN + 1):
        seen = set()
        for t in itertools.product('ab', repeat=n):
            w = ''.join(t)
            if w in seen: continue
            R = rot_all(w); seen.update(R)
            tests = [fold1odd(w), sfold(w), lfold(w), two(w)]
            for i, x in enumerate(tests): hits[i] += x
            if any(tests) and not prim(w):
                bad += 1; print('UNSOUND', w, tests)
    print(f'(1) soundness n<={MAXN}: necklaces in Fold1odd/Sfold/Lfold/Two = {hits}, nonprimitive members = {bad}')

# ---- (2) grammar for Lin_s and Lin_l
def grammar():
    G = {}
    G['R'] = [('b', 'b', 'Rt')]; G['Rt'] = [('b', 'Rt'), ()]
    G['I'] = [('a', 'Ti')]; G['Ti'] = [('a', 'Ti'), ('b', 'a', 'Ti'), ()]
    def eqpair(name, base):          # X base X' with X,X' in a(a|ba)*, #b equal; base = tuple of symbols
        F = name + 'F'
        G[name] = [('a', F)]
        G[F] = [('a', F), (F, 'a'), ('b', 'a', F, 'b', 'a'), base + ('a',)]
    def neqpair(name, base):
        F, Ge, Gt, Le, Lt = (name + x for x in ('F', 'Ge', 'Gt', 'Le', 'Lt'))
        G[name] = [('a', Gt), ('a', Lt)]
        G[Ge] = [('a', Ge), (Ge, 'a'), ('b', 'a', Ge), ('b', 'a', Ge, 'b', 'a'), base + ('a',)]
        G[Gt] = [('a', Gt), (Gt, 'a'), ('b', 'a', Gt, 'b', 'a'), ('b', 'a', Ge)]
        G[Le] = [('a', Le), (Le, 'a'), (Le, 'b', 'a'), ('b', 'a', Le, 'b', 'a'), base + ('a',)]
        G[Lt] = [('a', Lt), (Lt, 'a'), ('b', 'a', Lt, 'b', 'a'), (Le, 'b', 'a')]
    # Lin_s = I0 R I1 ... R I_{q-1} R, q>=3; s-fold: pair (I0,I_{q-1}) unequal, inner pairs equal
    eqpair('P1', ('R',)); eqpair('P2', ('R', 'Y', 'R'))
    G['Y'] = [('I',), ('P1',), ('P2',)]
    neqpair('N', ('R', 'Y', 'R'))
    G['Ws'] = [('N', 'R')]
    # Lin_l = R0 I R1 I ... I R_{q-1} I, q>=3: runs paired by length, first/last unequal, intervals free
    G['B'] = [('b', 'B', 'b'), ('b', 'b', 'Z', 'b', 'b')]          # equal-length long runs around Z
    G['Z'] = [('I',), ('I', 'B', 'I'), ('I', 'R', 'I')]            # Z: inner content between paired runs
    G['Zp'] = [('I', 'B', 'I'), ('I', 'R', 'I')]                    # q >= 3: at least one run inside
    G['Bn'] = [('b', 'Bn', 'b'), ('b', 'b', 'Bx', 'Zp', 'b', 'b'), ('b', 'b', 'Zp', 'Bx', 'b', 'b')]
    G['Bx'] = [('b', 'Bx'), ('b',)]                                  # unequal: extra b's on one side
    G['Wl'] = [('Bn', 'I')]
    return G

def linpred(w, which):
    # linear form: starts with interval (s) / long run (l); ends with long run (s) / interval (l)
    n = len(w)
    if which == 's':
        if not w or w[0] != 'a' or not w.endswith('bb') : return False
        d = decomp(w)
        if d is None: return False
        # check that w itself starts at an interval: rotate w so it starts at run: compare
        runs, ints = d
        q = len(runs)
        # reconstruct linear form I0 R1 ... R0: rotation of decomposition starting at an interval that begins at w[0]
        for k in range(q):
            v = ''.join(ints[(k + i) % q] + 'b' * runs[(k + i + 1) % q] for i in range(q))
            if v == w:
                s = [ints[(k + i) % q].count('b') for i in range(q)]
                return q >= 3 and s[0] != s[-1] and all(s[i] == s[q - 1 - i] for i in range(1, q - 1))
        return False
    else:
        if not w or w[0] != 'b' or w[-1] != 'a' or w[1:2] != 'b': return False
        d = decomp(w)
        if d is None: return False
        runs, ints = d; q = len(runs)
        for k in range(q):
            v = ''.join('b' * runs[(k + i) % q] + ints[(k + i) % q] for i in range(q))
            if v == w:
                l = [runs[(k + i) % q] for i in range(q)]
                return q >= 3 and l[0] != l[-1] and all(l[i] == l[q - 1 - i] for i in range(1, q - 1))
        return False

def check_grammar():
    G = grammar(); Ps = Parser(G, 'Ws'); Pl = Parser(G, 'Wl'); diff = 0; cnt = [0, 0]
    for n in range(1, GN + 1):
        for t in itertools.product('ab', repeat=n):
            w = ''.join(t)
            for i, (P, k) in enumerate(((Ps, 's'), (Pl, 'l'))):
                g = P.accepts(w); p = linpred(w, k); cnt[i] += p
                if g != p: diff += 1; print('GRAMMAR MISMATCH', k, w, g, p)
    print(f'(2) grammar vs linear predicate, all words n<={GN}: |Lin_s|={cnt[0]}, |Lin_l|={cnt[1]}, mismatches={diff}')

# ---- (3) containment
def word_of_gaps(x):
    return ''.join('a' + 'b' * xi for xi in x)

def in_sandwich(w):
    return fold1odd(w) or sfold(w, adj=True) or lfold(w, adj=True) or two(w)

def primes_of(n):
    out = []; m = n; p = 2
    while p * p <= m:
        if m % p == 0:
            out.append(p)
            while m % p == 0: m //= p
        p += 1
    if m > 1: out.append(m)
    return out

def containment():
    random.seed(1); missT = missF = totT = totF = 0
    for n in range(2, 31, 2):           # T: x = c + 2 e_s + e_{s+n/2}
        for c in range(0, 5):
            x = [c] * n; x[0] += 2; x[n // 2] += 1
            w = word_of_gaps(x)
            for r in range(0, len(w), max(1, len(w) // 7)):
                totT += 1; v = w[r:] + w[:r]
                if not fold1odd(v): missT += 1; print('T miss', n, c, r)
    for n in range(6, 211):
        P = primes_of(n)
        for p in P:
            for q in P:
                if p == q: continue
                for _ in range(6):
                    a = random.randrange(n); b = random.randrange(n); c = random.randrange(2, 6)
                    x = [0] * n
                    for k in range(p): x[(a + k * (n // p)) % n] += 1
                    for k in range(q): x[(b + k * (n // q)) % n] += c
                    w = word_of_gaps(x); r = random.randrange(len(w)); w = w[r:] + w[:r]
                    totF += 1
                    if not in_sandwich(w): missF += 1; print('F2 miss', n, p, q, a, b, c)
    print(f'(3) containment: T words tested {totT}, missed {missT}; F2 words tested {totF}, missed {missF}')

if __name__ == '__main__':
    containment(); check_grammar(); soundness()
