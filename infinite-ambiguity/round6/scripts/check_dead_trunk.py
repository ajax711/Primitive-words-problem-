#!/usr/bin/env python3
"""Checks for reports/dead-trunk.md (standard library only).

1. Clean splice identity (Lemma 1): random words w, defect words alpha that agree
   with w^infty outside [i,j), and clean segments z = w^infty[i, i+l) with
   l = j-i mod n give exactly w^M, M = (Kn-(j-i)+l)/n.
2. Unsplit vs split relations (Section 5): on a small CNF grammar inside Q the
   unsplit context relation R(x,y) is strictly larger than a split product,
   and the setwise colour product fails to be contained in the colour of the
   merged interval, so the Ramsey step of context-zero does not transfer.
3. Dead trunk (Theorem 2) and forced long dead window (Corollary 3) on the CNF
   grammar G_E for {#b - #a = 1}, which lies inside Q: every parse node of every
   single-defect word w^3 (one b turned into a) whose span contains the defect
   is checked by CYK never to derive a clean segment w^infty[i,i+l) with
   l = span mod n, max(1, span-(K-2)n) <= l <= LMAX.

Run: python3 scripts/check_dead_trunk.py
"""
import itertools
import random

random.seed(20261224)


def is_primitive(s):
    n = len(s)
    return n > 0 and (s + s).find(s, 1) == n


def per(w, a, b):
    n = len(w)
    return "".join(w[t % n] for t in range(a, b))


# ---------------------------------------------------------------- 1. splice
def check_splice(trials=20000):
    bad = 0
    for _ in range(trials):
        n = random.randint(2, 7)
        w = "".join(random.choice("ab") for _ in range(n))
        if not is_primitive(w):
            continue
        K = random.randint(2, 5)
        N = K * n
        i = random.randint(0, N - 1)
        j = random.randint(i + 1, N)
        s = j - i
        alpha = list(per(w, 0, N))
        for t in range(i, j):  # arbitrary inside the window
            alpha[t] = random.choice("ab")
        alpha = "".join(alpha)
        lmin = max(1, s - (K - 2) * n)
        for l in range(lmin, s + 3 * n + 1):
            if (l - s) % n:
                continue
            z = per(w, i, i + l)
            out = alpha[:i] + z + alpha[j:]
            M, r = divmod(len(out), n)
            if r or M < 2 or out != w * M:
                bad += 1
    return bad


# ------------------------------------------------------------- grammar G_E
# X_d for d in -2..2 derives exactly the nonempty words with #b-#a = d.
D = range(-2, 3)
BIN = [(d, d1, d - d1) for d in D for d1 in D if -2 <= d - d1 <= 2]
TERM = {"a": {-1}, "b": {1}}
START = 1


def cyk(s):
    n = len(s)
    T = {}
    for i, c in enumerate(s):
        T[(i, i + 1)] = set(TERM[c])
    for ln in range(2, n + 1):
        for i in range(0, n - ln + 1):
            j = i + ln
            S = set()
            for m in range(i + 1, j):
                L, R = T[(i, m)], T[(m, j)]
                if not L or not R:
                    continue
                for (d, d1, d2) in BIN:
                    if d1 in L and d2 in R:
                        S.add(d)
            T[(i, j)] = S
    return T


def parse_nodes(s, T):
    """All (A,i,j) occurring in some parse of s from START."""
    n = len(s)
    if START not in T[(0, n)]:
        return set()
    seen = set()
    stack = [(START, 0, n)]
    while stack:
        A, i, j = stack.pop()
        if (A, i, j) in seen:
            continue
        seen.add((A, i, j))
        for m in range(i + 1, j):
            for (d, d1, d2) in BIN:
                if d == A and d1 in T[(i, m)] and d2 in T[(m, j)]:
                    stack.append((d1, i, m))
                    stack.append((d2, m, j))
    return seen


def derives(A, z, cache):
    if z not in cache:
        cache[z] = cyk(z)[(0, len(z))]
    return A in cache[z]


def check_dead_trunk(nmax=7, LMAX_TURNS=3):
    K = 3
    words = nodes = checks = viol = 0
    win_ok = win_tot = 0
    cache = {}
    for n in range(2, nmax + 1):
        for w in map("".join, itertools.product("ab", repeat=n)):
            if w.count("b") - w.count("a") != 1:
                continue  # need diff(w)=1 so that w^3 with b->a has diff 1
            N = K * n
            base = w * K
            for f in range(N):
                if base[f] != "b":
                    continue
                alpha = base[:f] + "a" + base[f + 1:]
                T = cyk(alpha)
                P = parse_nodes(alpha, T)
                if not P:
                    continue
                words += 1
                trunk = [(A, i, j) for (A, i, j) in P if i <= f < j]
                for (A, i, j) in trunk:
                    nodes += 1
                    s = j - i
                    lmin = max(1, s - (K - 2) * n)
                    for l in range(lmin, s + LMAX_TURNS * n + 1):
                        if (l - s) % n:
                            continue
                        checks += 1
                        if derives(A, per(w, i, i + l), cache):
                            viol += 1
                # Corollary 3 on every trunk edge crossing the threshold.
                win_tot_local, win_ok_local = check_window(alpha, T, f, n, K)
                win_tot += win_tot_local
                win_ok += win_ok_local
    return words, nodes, checks, viol, win_tot, win_ok


def check_window(alpha, T, f, n, K):
    """For every trunk edge (parent span > (K-2)n, child span <= (K-2)n) in
    some parse, check child span >= min(f, N-f) - 2n + 1."""
    N = len(alpha)
    thr = (K - 2) * n
    need = min(f, N - f) - 2 * n + 1
    tot = ok = 0
    P = parse_nodes(alpha, T)
    for (A, i, j) in P:
        if not (i <= f < j) or j - i <= thr:
            continue
        for m in range(i + 1, j):
            for (d, d1, d2) in BIN:
                if d != A or d1 not in T[(i, m)] or d2 not in T[(m, j)]:
                    continue
                for (B, a, b) in ((d1, i, m), (d2, m, j)):
                    if (B, a, b) in P and a <= f < b and b - a <= thr:
                        tot += 1
                        ok += (b - a) >= need
    return tot, ok


# ------------------------------------------------- 2. unsplit vs split colour
def rel(x, y):
    """Unsplit relation R(x,y) = {(A,B): A =>* x B y} for G_E, via the
    offset invariant (every X_d derives every word of offset d)."""
    dxy = (x + y).count("b") - (x + y).count("a")
    out = set()
    for A in D:
        for B in D:
            if A - B != dxy:
                continue
            # need a tree: A -> ... with B at the hole; since all words of a
            # given offset are derivable and offsets in -2..2, test by CYK on
            # x + c + y where c is a witness yield of B, checking that some
            # parse uses B exactly on the middle interval.
            c = {-2: "aa", -1: "a", 0: "ab", 1: "b", 2: "bb"}[B]
            s = x + c + y
            T = cyk(s)
            if A not in T[(0, len(s))]:
                continue
            # top-down from A over all parses
            seen, st, found = set(), [(A, 0, len(s))], False
            while st and not found:
                X, i, j = st.pop()
                if (X, i, j) in seen:
                    continue
                seen.add((X, i, j))
                if (X, i, j) == (B, len(x), len(x) + len(c)):
                    found = True
                    break
                for m in range(i + 1, j):
                    for (d, d1, d2) in BIN:
                        if d == X and d1 in T[(i, m)] and d2 in T[(m, j)]:
                            if i <= len(x) and len(x) + len(c) <= j:
                                st.append((d1, i, m))
                                st.append((d2, m, j))
            if found:
                out.add((A, B))
    return frozenset(out)


def compose(R1, R2):
    return frozenset((a, c) for (a, b) in R1 for (b2, c) in R2 if b == b2)


def check_colours():
    words = lambda k: ["".join(p) for p in itertools.product("ab", repeat=k)]
    strict = 0
    total = 0
    for x1 in words(2):
        for x2 in words(2):
            R1, R2 = rel(x1, ""), rel(x2, "")
            Ru = rel(x1 + x2, "")
            total += 1
            assert compose(R1, R2) <= Ru
            strict += compose(R1, R2) < Ru
    col = lambda a: frozenset(rel(x, "") for x in words(a))
    c2, c4 = col(2), col(4)
    prod = frozenset(compose(r, s) for r in c2 for s in c2)
    return total, strict, len(prod - c4)


if __name__ == "__main__":
    b = check_splice()
    print("splice identity violations:", b)
    tot, strict, missing = check_colours()
    print("split products checked:", tot, "strictly smaller than unsplit:", strict,
          "| setwise products not in merged colour:", missing)
    words, nodes, checks, viol, wt, wo = check_dead_trunk()
    print("dead trunk: defect words", words, "trunk nodes", nodes,
          "clean-segment tests", checks, "violations", viol)
    print("forced window: trunk edges across threshold", wt, "satisfying bound", wo)
    assert b == 0 and viol == 0 and wt == wo
    print("all checks passed")
