#!/usr/bin/env python3
"""Checks for reports/local-detectors.md.

1. Excursion language E (first-return words): for a pinned start i, the end j = first
   return of the walk from i has Start_E(j) = {i}; no lift of length >= 2n is in E.
2. Centered detector T = {x a y : |x| = |y|}: for odd n it contains no clean segment
   from phase f-d to phase f+d+1 (any length) when w[f] = b; for even n it does so iff
   w[f + n/2] = b.
Run: python3 scripts/check_local_detectors.py
"""
import random
import sys
import os

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "check_cf_predictor.py")).read()
m = type(sys)("m")
exec(src.replace('if __name__ == "__main__":', 'if False:'), m.__dict__)

random.seed(5)
# E -> a D b | b R a | a b | b a ;  D: nonempty Dyck (a=( b=)), R: nonempty Dyck (b=( a=))
E = m.to_cnf([(0, ["a", 1, "b"]), (0, ["b", 2, "a"]), (0, ["a", "b"]), (0, ["b", "a"]),
              (1, ["a", 1, "b", 1]), (1, ["a", "b", 1]), (1, ["a", 1, "b"]), (1, ["a", "b"]),
              (2, ["b", 2, "a", 2]), (2, ["b", "a", 2]), (2, ["b", 2, "a"]), (2, ["b", "a"])], 0)
# T -> s T s | a   (s any letter)
T = m.to_cnf([(0, ["a", 0, "a"]), (0, ["a", 0, "b"]), (0, ["b", 0, "a"]), (0, ["b", 0, "b"]),
              (0, ["a"])], 0)


def first_return(w, i):
    n, s = len(w), 0
    for t in range(1, n + 1):
        s += 1 if w[(i + t - 1) % n] == "a" else -1
        if s == 0:
            return (i + t) % n, t
    return None


def check_excursion():
    rb, rt, V, st = E
    ok = tot = 0
    for n in (16, 24, 32):
        for _ in range(40):
            w = "".join(random.choice("ab") for _ in range(n))
            if not m.is_primitive(w):
                continue
            P = m.productive(rb, rt, V, w)
            Q = m.productive_turns(rb, rt, V, w)
            fr = first_return(w, 0)
            if fr is None:
                continue
            j, t = fr
            starts = [p for p in range(n) if (P[st][p] >> j) & 1]
            longs = [p for p in range(n) for q in range(n) if (Q[st][2][p] >> q) & 1]
            tot += 1
            ok += (starts == [0] and not longs)
    print("excursion: Start_E(first return) == {i} and no lift of length >= 2n: %d / %d" % (ok, tot))
    assert ok == tot


def check_center():
    rb, rt, V, st = T
    res = {}
    for n in (15, 17, 16, 18):
        dead = cond = tot = 0
        for _ in range(40):
            w = "".join(random.choice("ab") for _ in range(n))
            if not m.is_primitive(w) or "b" not in w:
                continue
            f = random.choice([i for i in range(n) if w[i] == "b"])
            d = random.randrange(2 * n, 3 * n)
            h, j = (f - d) % n, (f + d + 1) % n
            P = m.productive(rb, rt, V, w)
            isdead = not ((P[st][h] >> j) & 1)
            tot += 1
            dead += isdead
            if n % 2 == 0:
                assert isdead == (w[(f + n // 2) % n] == "b")
        res[n] = dead / tot
        print("center detector: n=%d  fraction dead %.2f" % (n, dead / tot))
    assert res[15] == 1.0 and res[17] == 1.0


if __name__ == "__main__":
    check_excursion()
    check_center()
    print("checks passed")
