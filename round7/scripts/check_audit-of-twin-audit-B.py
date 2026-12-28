"""Checks for audit-of-twin-audit-B.md (agent B). Standard library, a few seconds."""
import itertools, re
from functools import lru_cache
# 1. rule of H_t: partition of the values, half of the digits per ratio, all words on shells with R >= 2^t
for t in range(1, 7):
    q = 2 ** t; E = set(range(q // 2, q)); I = {d for d in range(2 * q) if d % q < q // 2}
    assert 2 * len(E) == q and 2 * len(I) == 2 * q
    for v in range(20 * q): assert (v % q in E) + (v % (2 * q) in I) == 1
for t, M in ((2, 3), (2, 4), (3, 3)):
    q = 2 ** t; R = q; W = set(); cos = {}
    for x in itertools.product(range(R - 1, 2 * R - 1), repeat=M):
        k = 0; w = []; dg = []
        for l in range(M - 1, 0, -1):
            v = x[l] - k; assert v >= 0; r = q if v % q >= q // 2 else 2 * q; w.append(r); dg.append(v % r); k = v // r
        assert x[0] >= k; W.add(tuple(w))
    assert len(W) == 2 ** (M - 1)
print("1 rule of H_t: unique (ratio, digit), half of the digits used, all words occur on the shell R = 2^t")
# 2. ceiling grammar times slice automaton: generic tree count = mismatches (even length), 1 (odd); bounded by number of a's
def trees_even(w):
    @lru_cache(None)
    def C(c, i, j):                       # C -> X C X | c
        return int(w[i] == c) if j == i + 1 else (C(c, i + 1, j - 1) if j - i >= 3 else 0)
    n = len(w); return sum(C("a", 0, k) * C("b", k, n) + C("b", 0, k) * C("a", k, n) for k in range(1, n))
n = 0; best = 0
for L in range(6, 19):
    for r in itertools.product("ab", repeat=L - 3):
        w = "aab" + "".join(r)
        if w[-1] != "b" or not re.fullmatch("a(ab+)+a(ab+)+", w): continue
        n += 1; prim = (w + w).find(w, 1) == L
        if L % 2: assert prim; continue
        h = L // 2; mis = sum(a != b for a, b in zip(w[:h], w[h:])); assert trees_even(w) == mis and (mis > 0) == prim
        assert mis <= min(h, w.count("a")); best = max(best, mis)
print("2 all", n, "slice words of length <= 18: trees = mismatches <= min(L/2, #a); largest value", best)
print("all checks pass")
