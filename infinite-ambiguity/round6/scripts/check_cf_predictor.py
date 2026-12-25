#!/usr/bin/env python3
"""Exact test of the CF predictor property (reports/cf-predictor.md).

For a CNF grammar H and a word w of length n, the triple (A,p,q) is productive
when A derives some segment w^inf[p, p+l) with l >= 1 and p+l = q (mod n).  These
are the productive nonterminals of H intersected with the n-state cyclic
automaton of w, computed by a fixpoint with bitsets.  The accepted residues are
  S(w) = { k : (start, -k mod n, 0) productive },
i.e. every lift x_k W^t of every length is accounted for.  The predictor property (P)
with flipped letter 'a' is: S nonempty and w[(-k-1) mod n] == 'b' for all k in S.
depth(k) = min(k, n-k); a residue is deep if depth >= KAPPA.

Run: python3 scripts/check_cf_predictor.py
"""
import random

random.seed(11)
KAPPA = 4


def productive(rules_bin, rules_term, V, w):
    n = len(w)
    full = (1 << n) - 1
    # P[A][p] = bitmask of q
    P = [[0] * n for _ in range(V)]
    for (A, c) in rules_term:
        for p in range(n):
            if w[p] == c:
                P[A][p] |= 1 << ((p + 1) % n)
    changed = True
    while changed:
        changed = False
        for (A, B, C) in rules_bin:
            PB, PC, PA = P[B], P[C], P[A]
            for p in range(n):
                m = PB[p]
                if not m:
                    continue
                acc = 0
                r = 0
                while m:
                    if m & 1:
                        acc |= PC[r]
                        if acc == full:
                            break
                    m >>= 1
                    r += 1
                if acc & ~PA[p]:
                    PA[p] |= acc
                    changed = True
    return P


def productive_turns(rules_bin, rules_term, V, w):
    """Q[A][T][p] = mask of q such that A derives w^inf[p, p+l) with
    l = ((q-p) mod n) + n*T', T' >= T for T = 2 (capped), exactly T for T < 2."""
    n = len(w)
    Q = [[[0] * n for _ in range(3)] for _ in range(V)]
    for (A, c) in rules_term:
        for p in range(n):
            if w[p] == c:
                if n == 1:
                    Q[A][1][p] |= 1
                else:
                    Q[A][0][p] |= 1 << ((p + 1) % n)
    # I[r][d] = mask of q with (q-r) mod n >= n-d  (carry when first part has residue d)
    I = [[0] * n for _ in range(n)]
    for r in range(n):
        for d in range(1, n):
            m = 0
            for q in range(n):
                if (q - r) % n >= n - d:
                    m |= 1 << q
            I[r][d] = m
    changed = True
    while changed:
        changed = False
        for (A, B, C) in rules_bin:
            for T1 in range(3):
                for p in range(n):
                    mb = Q[B][T1][p]
                    r = 0
                    while mb:
                        if mb & 1:
                            d1 = (r - p) % n
                            Ic = I[r][d1] if d1 else 0
                            for T2 in range(3):
                                m2 = Q[C][T2][r]
                                if not m2:
                                    continue
                                for (mm, T) in ((m2 & ~Ic, T1 + T2), (m2 & Ic, T1 + T2 + 1)):
                                    if mm:
                                        T = min(T, 2)
                                        if mm & ~Q[A][T][p]:
                                            Q[A][T][p] |= mm
                                            changed = True
                        mb >>= 1
                        r += 1
    return Q


def accepted_long(Q, start, n):
    return [k for k in range(n) if Q[start][2][(-k) % n] & 1]


def accepted(P, start, n):
    return [k for k in range(n) if (P[start][(-k) % n] >> 0) & 1]


def rand_grammar(V):
    rb = set()
    for A in range(V):
        for _ in range(random.randint(1, 3)):
            rb.add((A, random.randrange(V), random.randrange(V)))
    rt = set()
    for A in range(V):
        for c in "ab":
            if random.random() < 0.35:
                rt.add((A, c))
    if not rt:
        rt.add((random.randrange(V), random.choice("ab")))
    return sorted(rb), sorted(rt)


# Even palindromes of length >= 2 in CNF: S -> A X | B Y | A A2 | B B2 ...
PAL = ([(0, 1, 2), (0, 3, 4), (2, 0, 1), (4, 0, 3), (0, 1, 1), (0, 3, 3)],
       [(1, "a"), (3, "b")])
# S -> P P (concatenation of two even palindromes): S=5, P=0
PAL2 = (PAL[0] + [(5, 0, 0)], PAL[1])


def is_primitive(u):
    return (u + u).find(u, 1) == len(u)


def survey(grammars, ns, words):
    rows = []
    for n in ns:
        tot = pc = deep = 0
        sizes = []
        for (rb, rt, V, start) in grammars:
            for _ in range(words):
                w = "".join(random.choice("ab") for _ in range(n))
                if not is_primitive(w):
                    continue
                P = productive(rb, rt, V, w)
                S = accepted(P, start, n)
                tot += 1
                if not S:
                    continue
                sizes.append(len(S))
                if all(w[(-k - 1) % n] == "b" for k in S):
                    pc += 1
                    Q = productive_turns(rb, rt, V, w)
                    SL = accepted_long(Q, start, n)
                    if any(min(k, n - k) >= KAPPA for k in SL):
                        deep += 1
        rows.append((n, tot, pc / tot, deep / tot,
                     (sum(sizes) / len(sizes)) if sizes else 0.0))
    return rows


# ---------------------------------------------------------------- designed family
def to_cnf(rules, start):
    """rules: list of (A, [symbols]) with A int, symbols int or 'a'/'b', no
    epsilon or unit rules.  Returns (rules_bin, rules_term, V, start)."""
    nxt = [1 + max(max(A for A, _ in rules),
                   max((s for _, rhs in rules for s in rhs if isinstance(s, int)), default=0))]
    term = {}

    def T(c):
        if c not in term:
            term[c] = nxt[0]
            nxt[0] += 1
        return term[c]
    rb, rt = [], []
    for A, rhs in rules:
        if len(rhs) == 1:
            assert isinstance(rhs[0], str)
            rt.append((A, rhs[0]))
            continue
        syms = [s if isinstance(s, int) else T(s) for s in rhs]
        cur = A
        while len(syms) > 2:
            N = nxt[0]
            nxt[0] += 1
            rb.append((cur, syms[0], N))
            cur, syms = N, syms[1:]
        rb.append((cur, syms[0], syms[1]))
    for c, N in term.items():
        rt.append((N, c))
    return sorted(set(rb)), sorted(set(rt)), nxt[0], start



# Y_run = { a^m b v b a^r : m > r >= 1 }   (linear CFL)
Y_RUN = to_cnf([(0, ["a", 0, "a"]), (0, ["a", 1, "a"]), (1, ["a", 1]), (1, ["a", 2]),
                (2, ["b", 3, "b"]), (2, ["b", "b"]),
                (3, ["a", 3]), (3, ["b", 3]), (3, ["a"]), (3, ["b"])], 0)
# a.Dyck with a = '(' and b = ')'
A_DYCK = to_cnf([(0, ["a"]), (0, ["a", 1]), (1, ["a", "b"]), (1, ["a", 1, "b"]),
                 (1, ["a", "b", 1]), (1, ["a", 1, "b", 1])], 0)


def phase_scan(g, w, pin=None):
    """Return (#phases j where (P) holds with a deep accepted lift of any length,
               #phases j where (P) holds with a deep accepted lift of length >= 2n,
               whether some such long deep accepted lift starts at phase `pin`)."""
    rb, rt, V, st = g
    n = len(w)
    P = productive(rb, rt, V, w)
    Q = productive_turns(rb, rt, V, w)
    any_deep = long_deep = 0
    pinned = False
    for j in range(n):
        S = [k for k in range(n) if (P[st][(j - k) % n] >> j) & 1]
        if not S or not all(w[(j - k - 1) % n] == "b" for k in S):
            continue
        if any(min(k, n - k) >= n // 8 for k in S):
            any_deep += 1
        SL = [k for k in range(n) if (Q[st][2][(j - k) % n] >> j) & 1
              and min(k, n - k) >= n // 8]
        if SL:
            long_deep += 1
            if pin is not None and (j - pin) % n in SL:
                pinned = True
    return any_deep, long_deep, pinned


def a_runs(w):
    """Cyclic maximal a-runs as (start, length)."""
    n = len(w)
    if "b" not in w:
        return []
    s = w.index("b")
    out, i = [], 0
    u = w[s + 1:] + w[:s + 1]
    while i < n:
        if u[i] == "a":
            k = i
            while u[k] == "a":
                k += 1
            out.append(((s + 1 + i) % n, k - i))
            i = k
        else:
            i += 1
    return out


def y_run_event(w):
    """Proposition C: some phase j = s'+R-1 (run s' of length >= R-1) and a longest-run
    start s with j-s deep.  Equals the fixpoint verdict (checked below)."""
    n = len(w)
    R = a_runs(w)
    if not R:
        return False
    M = max(l for _, l in R)
    if M < 2:
        return False
    tops = [st for st, l in R if l == M]
    for st, l in R:
        if l >= M - 1:
            j = (st + M - 1) % n
            if any(min((j - t) % n, n - (j - t) % n) >= n // 8 for t in tops):
                return True
    return False


def designed(ns=(24, 48, 96), words=(120, 80, 40)):
    out = {}
    for name, g in (("Y_run", Y_RUN), ("a.Dyck", A_DYCK)):
        for n, W in zip(ns, words):
            cnt = fr = pn = 0
            ad = 0
            for _ in range(W):
                w = "".join(random.choice("ab") for _ in range(n - 1)) + "b"
                if not is_primitive(w):
                    continue
                cnt += 1
                a, l, pin = phase_scan(g, w, pin=0)
                if name == "Y_run":
                    assert (l > 0) == y_run_event(w)
                ad += a
                fr += (l > 0)
                pn += pin
            out[(name, n)] = (ad / cnt, fr / cnt, pn / cnt)
            print("  %-6s n=%3d  mean #deep-(P) phases %.2f   Pr[some phase, long deep] %.3f"
                  "   Pr[pinned start 0, long deep] %.3f" % ((name, n) + out[(name, n)]), flush=True)
    return out


if __name__ == "__main__":
    gs = []
    while len(gs) < 400:
        V = random.choice([2, 3, 4])
        rb, rt = rand_grammar(V)
        gs.append((rb, rt, V, 0))
    print("random CNF grammars (400), (P) frequency and deep-(P) frequency")
    print("  n   words   Pr[P]    Pr[P, deep residue of a lift >= 2n]   mean |S| (nonempty)")
    rows = survey(gs, (12, 24, 48, 96), 6)
    for r in rows:
        print("%4d  %5d   %.4f   %.4f               %.1f" % r)
    print("palindromes / two palindromes:")
    for name, (rb, rt), V, st in (("PAL", PAL, 5, 0), ("PAL2", PAL2, 6, 5)):
        rr = survey([(rb, rt, V, st)], (12, 24, 48, 96), 200)
        print(" ", name, ["n=%d P=%.3f deep=%.3f |S|=%.1f" % (a, c, d, e)
                          for (a, b, c, d, e) in rr])
    assert rows[-1][3] <= rows[0][3] + 1e-9
    print("designed languages (w ends in b, pinned start = phase 0):")
    d = designed()
    # a.Dyck: deep (P) at about sqrt(n) phases, but never with a long lift
    assert d[("a.Dyck", 96)][0] > d[("a.Dyck", 24)][0] and d[("a.Dyck", 96)][1] == 0
    # Y_run: long deep predictor at some phase with constant probability (counterexample
    # to the free-phase CF predictor lemma); with the start pinned it decays
    assert d[("Y_run", 96)][1] >= 0.3 and d[("Y_run", 96)][2] <= d[("Y_run", 24)][2] + 0.05
    print("Y_run exact characterisation (fixpoint-validated above), large n:")
    for n in (256, 1024, 4096):
        T = 1500
        f = sum(y_run_event("".join(random.choice("ab") for _ in range(n))) for _ in range(T)) / T
        print("  n=%5d  Pr[some phase: long deep prediction] %.3f" % (n, f))
        assert f >= 0.4
    print("checks passed")
