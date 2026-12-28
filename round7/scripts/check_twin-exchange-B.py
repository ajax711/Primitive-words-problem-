"""Checks for twin-exchange-B.md. Standard library.
A Theorem X mechanism: two different ratio words, same sign, offsets in the class of a common base x; one of the two splices meets the diagonal.
B the fixed hash grammar H: tree counts by dynamic programming on all short words against the formula; all accepted words primitive."""
import itertools, random
from fractions import Fraction as F
from functools import lru_cache
random.seed(5)
def coeffs(z, c, W):      # coordinates of z-c in the chain basis (a_l,b_l) + e_1 ; returns list of edge coefficients and root
    k = F(0); out = []
    for l in range(len(z) - 1, 0, -1):
        a, b = W[l - 1]; k = (z[l] - c[l] - (W[l][0] * k if l < len(W) else 0)) / F(b); out.append(k)
    return out, z[0] - c[0] - (W[0][0] * k if W else 0)
def psi(W, d):
    v = F(1); s = F(0)
    for l, x in enumerate(d):
        s += v * x
        if l < len(W): v *= F(-W[l][0], W[l][1])
    return s
def member(u, c, s, t, eps):
    ex, A = coeffs(u, c[0], s); ey, B = coeffs(u, c[1], t); tw, v = (B, A - B) if eps > 0 else (A, B - A)
    L = ex + ey + [tw, v]; return all(q >= 0 and q.denominator == 1 for q in L)
def offs(x, W):           # random offset congruent to x modulo Lambda_W, entries >= 0
    c = [v + 6 ** len(x) for v in x]; c[0] += random.randint(0, 9)
    for l, (a, b) in enumerate(W):
        k = random.randint(-9, 9); c[l] += a * k; c[l + 1] += b * k
    return c
AB = [(a, b) for a in (1, 2, 3) for b in (1, 2, 3)]; tests = 0
for _ in range(1500):
    M = random.randint(2, 6); s = [random.choice(AB) for _ in range(M - 1)]; t = [random.choice(AB) for _ in range(M - 1)]
    if all(F(*p) == F(*q) for p, q in zip(s, t)): continue
    x = [random.randint(1, 30) for _ in range(M)]; eps = random.choice((1, -1)); Q = 6 ** M
    c12 = (offs(x, s), offs(x, t)); c21 = (offs(x, t), offs(x, s))
    while True:
        w = [random.randint(1, 5)]
        for _ in range(M - 1): w.append(4 * w[-1] + random.randint(1, 50))
        w = w[::-1]
        if psi(s, w) != psi(t, w): break
    hit = False; n = 1
    while not hit and n < 10 ** 30:
        u = [a + Q * n * b for a, b in zip(x, w)]
        hit = member(u, c12, s, t, eps) or member(u, c21, t, s, eps); n *= 10
    assert hit; tests += 1
print("A", tests, "random pairs of different forms: one of the two splices always contains a diagonal point")
RULES = {"S": ["aabNG"], "N": ["bNb", "PGaab", "GaabP"], "P": ["bP", "b"], "G": ["", "EG", "IG"],
         "E": ["bEbb", "abb"], "I": ["bIbbbb", "ab", "abbb"]}
def trees(w):
    @lru_cache(None)
    def sym(X, i, j):
        if X in "ab": return int(j == i + 1 and w[i] == X)
        return sum(seq(r, i, j) for r in RULES[X])
    @lru_cache(None)
    def seq(r, i, j):
        if not r: return int(i == j)
        if len(r) == 1: return sym(r, i, j)
        if r[0] in "ab": return seq(r[1:], i + 1, j) if i < j and w[i] == r[0] else 0
        lo = i if r[0] == "G" else i + 1
        return sum(a * seq(r[1:], k, j) for k in range(lo, j + 1) for a in (sym(r[0], i, k),) if a)
    return sym("S", 0, len(w))
def h(x):
    k = 0
    for l in range(len(x) - 1, 0, -1):
        v = x[l] - 1 - k
        if v < 0: return None
        k = v // (2 if v % 2 else 4)
    v = x[0] - 1 - k; return v if v >= 0 else None
def word(x, y): f = lambda z: "a" + "".join("a" + "b" * v for v in z); return f(x) + f(y)
def prim(w): return (w + w).find(w, 1) == len(w)
def comps(maxsum, maxlen):
    for m in range(1, maxlen + 1):
        for x in itertools.product(range(1, maxsum + 1), repeat=m):
            if sum(x) <= maxsum: yield x
X = list(comps(7, 4)); n = acc = 0
for x in X:
    for y in X:
        if sum(x) + sum(y) > 11: continue
        w = word(x, y); a, b = h(x), h(y); want = int(a is not None and b is not None and a != b)
        assert trees(w) == want; n += 1; acc += want
        if want: assert prim(w)
print("B", n, "words of a(ab+)+a(ab+)+:", acc, "accepted, each with exactly one tree, all primitive")
bad = 0
for m in range(0, 11):
    for w in itertools.product("ab", repeat=m):
        w = "".join(w); c = trees(w)
        if c: assert c == 1 and prim(w) and w.startswith("aab") and w.count("aa") == 2; bad += 1
print("B all words of length <= 10:", bad, "accepted, all primitive, of the right form")
for M, R in ((3, 6), (4, 4)):
    pts = cov = 0; types = set()
    def wd(x):
        k = 0; o = []
        for l in range(len(x) - 1, 0, -1):
            v = x[l] - 1 - k; r = 2 if v % 2 else 4; o.append(r); k = v // r
        return tuple(o)
    S = list(itertools.product(range(R, 2 * R), repeat=M)); H = [(h(x), wd(x)) for x in S]; assert all(a is not None for a, _ in H)
    for a, p in H:
        for b, q in H:
            pts += 1
            if a != b: cov += 1; types.add((p, q))
    assert len(types) == 4 ** (M - 1) and pts - cov <= pts / R
    print("B shell M=%d R=%d: %d of %d points covered, %d types of pairs, %d of them matched" % (M, R, cov, pts, len(types), sum(p == q for p, q in types)))
print("all checks pass")
