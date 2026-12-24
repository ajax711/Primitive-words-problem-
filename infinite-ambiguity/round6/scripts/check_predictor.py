#!/usr/bin/env python3
"""Checks for reports/predictor.md (standard library only).

A language Y "predicts" for w at end phase j (take j = 0) if
  (i)  some clean segment w^inf[p - t n, j) (length >= 1) ending at phase j lies in Y, and
  (ii) every such segment in Y starts at a phase p with w[p-1] = 'b'.
Index k = (j - p) mod n is the residual length of the segment modulo n.

For random DFAs Y and uniform random w we estimate
  P_all(n)   = Pr[Y predicts],
  P_deep(n)  = Pr[Y predicts and every accepted k >= KCUT]   (Theorem 2 says -> 0),
and confirm the exact power language Pow is a perfect predictor with k = 0.
Run: python3 scripts/check_predictor.py
"""
import random

random.seed(7)
KCUT = 4


def rand_dfa(s):
    d = {(q, c): random.randrange(s) for q in range(s) for c in "ab"}
    F = {q for q in range(s) if random.random() < 0.4}
    return d, F


def run(d, q, z):
    for c in z:
        q = d[(q, c)]
    return q


def predicts(d, F, w):
    n = len(w)
    s = 1 + max(q for (q, _) in d)
    W = w  # w^inf[j, j+n) with j = 0
    fW = {q: run(d, q, W) for q in range(s)}
    acc = []
    for k in range(0, n):          # x = w^inf[-k, 0) = last k letters of w
        x = w[n - k:] if k else ""
        q = run(d, 0, x)
        hit = False
        for t in range(0, s + 2):  # functional graph of fW cycles within s steps
            if (k + t * n) >= 1 and q in F:
                hit = True
                break
            q = fW[q]
        if hit:
            acc.append(k)
    if not acc:
        return None
    for k in acc:                  # start phase p = -k, preceding letter w[p-1]
        if w[(-k - 1) % n] != "b":
            return None
    return min(acc)


def is_primitive(u):
    return (u + u).find(u, 1) == len(u)


def pow_predicts(w):
    n = len(w)
    acc = []
    for k in range(n):
        for t in range(2, 5):      # lifts of length >= 2n only
            z = (w[n - k:] if k else "") + w * t
            if not is_primitive(z):
                acc.append(k)
                break
    ok = acc and all(w[(-k - 1) % n] == "b" for k in acc)
    return acc, ok


if __name__ == "__main__":
    DFAS, WORDS = 300, 20
    dfas = [rand_dfa(random.choice([2, 3, 4, 5])) for _ in range(DFAS)]
    print(" n   P_all    P_deep(k>=%d)  max accepted min-k   #(k >= n/8)" % KCUT)
    deep_series = []
    for n in (16, 64, 256, 1024):
        tot = allc = deep = 0
        mk = 0
        far = 0
        for d, F in dfas:
            for _ in range(WORDS):
                w = "".join(random.choice("ab") for _ in range(n))
                if not is_primitive(w):
                    continue
                tot += 1
                r = predicts(d, F, w)
                if r is not None:
                    allc += 1
                    deep += r >= KCUT
                    mk = max(mk, r)
                    far += r >= n // 8
        deep_series.append((n, mk, far))
        print("%4d  %.4f   %.5f        %3d                %d" % (n, allc / tot, deep / tot, mk, far))
    pw = 0
    for _ in range(200):
        w = "".join(random.choice("ab") for _ in range(24))
        if not is_primitive(w) or w[-1] != "b":
            continue
        acc, ok = pow_predicts(w)
        assert acc == [0] and ok
        pw += 1
    print("Pow predicts with accepted residues exactly {0}:", pw, "words")
    assert all(far == 0 for (n, mk, far) in deep_series if n >= 64)
    print("checks passed")
