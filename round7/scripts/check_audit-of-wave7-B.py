"""Independent tests for audit-of-wave7-B.md (Agent B). Standard library. D's scripts were read before writing this one.
1 two-sided shell family of audit-wave7 sec.2; 2 alternation claim and its converse; 3 DCW counterexample of audit-size-A sec.2."""
import itertools, random
from math import gcd
random.seed(11)
# ---------- 1
RULE = {0: (4, 0), 1: (2, 1), 2: (4, 2), 3: (2, 1)}
def piece(x, y):
    """membership data from explicit multiplicities; returns (word, xdig, ydig, sign) or None"""
    w = []; dx = []; dy = []; kx = ky = 0
    for l in range(len(x) - 1, 0, -1):
        v = x[l] - kx; u = y[l] - ky
        if v < 0 or u < 0: return None
        r, d = RULE[v % 4]; w.append(r); dx.append(d); dy.append(u % r); kx = v // r; ky = u // r
    a, b = x[0] - kx, y[0] - ky
    if a < 0 or b < 0 or a == b: return None
    return tuple(w), tuple(dx), tuple(dy), a > b
def brute_count(x, y):
    """number of (word, x-digits allowed by the rule, y-digits, sign) whose set contains (x,y): search over ALL data"""
    M = len(x); n = 0
    def solve(z, w, dig):
        k = 0
        for l in range(M - 1, 0, -1):
            v = z[l] - k - dig[l - 1]
            if v < 0 or v % w[l - 1]: return None
            k = v // w[l - 1]
        return z[0] - k if z[0] >= k else None
    for w in itertools.product((2, 4), repeat=M - 1):
        for dx in itertools.product(*[((1,) if r == 2 else (0, 2)) for r in w]):
            a = solve(x, w, dx)
            if a is None: continue
            for dy in itertools.product(*[range(r) for r in w]):
                b = solve(y, w, dy)
                if b is not None and a != b: n += 1
    return n
n = 0
for z in itertools.product(range(6), repeat=6):              # everywhere, not only on a shell
    c = brute_count(z[:3], z[3:]); assert c == (piece(z[:3], z[3:]) is not None); n += 1
    if z[:3] == z[3:]: assert c == 0
print("1a M=3, all", n, "points with entries < 6: ply <= 1, diagonal avoided")
for M, R in ((2, 2), (3, 2), (3, 4), (3, 6), (4, 3)):
    words = {}; left = eq = 0; pts = 0
    for z in itertools.product(range(R - 1, 2 * R - 1), repeat=2 * M):
        p = piece(z[:M], z[M:]); pts += 1
        if p: words[p[0]] = words.get(p[0], 0) + 1
        elif z[:M] != z[M:]:
            left += 1
            d = [a - b for a, b in zip(z[:M], z[M:])]       # C's forms, ratios {2,3}: at least one is nonzero
            ok = False
            for r in itertools.product((2, 3), repeat=M - 1):
                t = 0; den = 1; val = d[0] * 6 ** (M - 1); q = 6 ** (M - 1)
                for l in range(1, M): q = -q // r[l - 1] if q % r[l - 1] == 0 else 1 / 0; val += d[l] * q
                ok |= val != 0
            assert ok
    assert len(words) == 2 ** (M - 1)
    print("1b shell M=%d R=%d: %d points, %d types (weights %d..%d), %d off-diagonal points left, all seen by some {2,3}-form"
          % (M, R, pts, len(words), min(words.values()), max(words.values()), left))
# ---------- 2
def alt(s, t):
    c = [(a > b) - (a < b) for a, b in zip(s, t)]
    return any(all(c[l] * (-1) ** l * e >= 0 for l in range(len(c))) for e in (1, -1))
def root(u, r):
    k = 0
    for l in range(len(u) - 1, 0, -1):
        v = u[l] - k
        if v < 0: return None
        k = v // r[l - 1]
    return u[0] - k if u[0] >= k else None
from fractions import Fraction as F
def rootq(u, r):
    k = F(0)
    for l in range(len(u) - 1, 0, -1):
        v = u[l] - k
        if v < 0: return None
        k = v / r[l - 1]
    return u[0] - k if u[0] >= k else None
def witness(s, t):
    """converse: choose the T-values from the top so that each disagreement is steered; returns the two signs found"""
    M = len(s) + 1; sg = set()
    for ch in itertools.product((0, 1), repeat=M - 1):       # ch=0: minimal u_l (one of the T is 0), ch=1: large u_l
        u = [F(1)]; ts = tt = F(1)
        for l in range(M - 2, -1, -1):
            ks, kt = ts / s[l], tt / t[l]; x = max(ks, kt) + (0 if ch[l] == 0 else 100 * (1 + max(ks, kt)))
            u.append(x); ts, tt = x - ks, x - kt
        u = u[::-1]; a, b = rootq(u, s), rootq(u, t); assert a is not None and b is not None
        sg.add((a > b) - (a < b))
    return sg
na = nn = 0
for A in ((2, 3), (2, 3, 5)):
    for M in range(2, 7 if len(A) == 2 else 5):
        for s in itertools.product(A, repeat=M - 1):
            for t in itertools.product(A, repeat=M - 1):
                if s == t: continue
                sg = witness(s, t)
                if alt(s, t): assert not {1, -1} <= sg; na += 1
                else: assert {1, -1} <= sg; nn += 1
print("2a real cone: %d alternating pairs, constant sign; %d other pairs, both signs (explicit witnesses)" % (na, nn))
c = 0
for M, B in ((2, 40), (3, 16), (4, 9)):
    for s in itertools.product((2, 3, 4), repeat=M - 1):
        for t in itertools.product((2, 3, 4), repeat=M - 1):
            if s == t or not alt(s, t): continue
            sg = set()
            for u in itertools.product(range(B), repeat=M):
                a, b = root(u, s), root(u, t)
                if a is not None and b is not None: sg.add((a > b) - (a < b))
            assert not {1, -1} <= sg; c += 1
print("2b residue digits, integer points: constant sign on", c, "alternating pairs over {2,3,4}")
cnt = sum(1 for M in range(3, 7) for s in itertools.product((2, 3), repeat=M - 1) for t in itertools.product((2, 3), repeat=M - 1)
          if s[0] != t[0] and s[-1] != t[-1] and alt(s, t))
print("2c alternating pairs that differ first and last, M<=6:", cnt); assert cnt == 80
# ---------- 3
def primes_of(n): return [q for q in (2, 3, 5, 7, 11, 13, 17, 19) if n % q == 0]
for n, p in ((210, 2), (1260, 2), (15015, 3), (45045, 3)):
    P = primes_of(n); pa = p
    while n % (pa * p) == 0: pa *= p
    x = [(i % (n // p) == 0) + (i % pa == 0) for i in range(n)]
    f = [int(i % (n // p) == 0) for i in range(n)]; g = [int(i % pa == 0) for i in range(n)]
    assert all(f[i] == f[(i + n // p) % n] for i in range(n))
    assert all(g[i] == g[(i + n // q) % n] for q in P if q != p for i in range(n))
    assert all(any(x[i] != x[(i + n // q) % n] for i in range(n)) for q in P)
    for q in P:
        if q == p: continue
        for i in range(n):
            for j in range(1, q):
                k = (i + j * n // q) % n
                if x[i] != x[k]: assert f[i] + f[k] == 1
    assert sum(f) == p < len(P) - 1
    print("3 n=%d p=%d omega=%d: primitive, in W_n, %d positions for %d primes" % (n, p, len(P), sum(f), len(P) - 1))
print("all checks pass")
